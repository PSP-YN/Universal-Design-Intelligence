import { useCallback, useEffect, useMemo, useRef, useSyncExternalStore } from "react";

export type QueryKey = readonly unknown[];
export type QueryStatus = "idle" | "loading" | "success" | "error";

export interface QuerySnapshot<TData = unknown> {
  status: QueryStatus;
  data: TData | undefined;
  error: unknown;
  isFetching: boolean;
  updatedAt: number;
}

export interface FetchQueryOptions<TData> {
  queryKey: QueryKey;
  queryFn: (context: { signal: AbortSignal; queryKey: QueryKey }) => Promise<TData>;
  staleTime?: number;
  cacheTime?: number;
  retry?: number;
  retryDelay?: number | ((attempt: number) => number);
}

interface QueryEntry<TData = unknown> {
  key: QueryKey;
  snapshot: QuerySnapshot<TData>;
  listeners: Set<() => void>;
  promise?: Promise<TData>;
  controller?: AbortController;
  requestId: number;
  cacheTime: number;
}

const IDLE: QuerySnapshot<never> = Object.freeze({
  status: "idle",
  data: undefined,
  error: undefined,
  isFetching: false,
  updatedAt: 0,
});

function encodeKeyPart(value: unknown): string {
  if (value === null) return "null";
  if (value === undefined) return "undefined";
  if (typeof value === "string") return JSON.stringify(value);
  if (typeof value === "number" || typeof value === "boolean") return String(value);
  if (Array.isArray(value)) return `[${value.map(encodeKeyPart).join(",")}]`;
  if (typeof value === "object") {
    const record = value as Record<string, unknown>;
    return `{${Object.keys(record).sort().map((key) => `${JSON.stringify(key)}:${encodeKeyPart(record[key])}`).join(",")}}`;
  }
  throw new TypeError("Query keys must contain only serializable primitives, arrays, and plain objects.");
}

export function hashQueryKey(key: QueryKey): string {
  return encodeKeyPart(key);
}

function isPrefix(prefix: QueryKey, key: QueryKey): boolean {
  return prefix.length <= key.length && prefix.every((part, index) => encodeKeyPart(part) === encodeKeyPart(key[index]));
}

export class QueryClient {
  private readonly entries = new Map<string, QueryEntry>();
  private readonly maxEntries: number;

  constructor(options: { maxEntries?: number } = {}) {
    this.maxEntries = Math.max(1, Math.floor(options.maxEntries ?? 100));
  }

  private trimCache(protectedHash?: string): void {
    if (this.entries.size <= this.maxEntries) return;
    const candidates = [...this.entries.entries()]
      .filter(([hash, entry]) => hash !== protectedHash && !entry.promise && entry.listeners.size === 0)
      .sort((a, b) => (a[1].snapshot.updatedAt || 0) - (b[1].snapshot.updatedAt || 0));
    while (this.entries.size > this.maxEntries && candidates.length) {
      const [hash] = candidates.shift()!;
      this.entries.delete(hash);
    }
  }

  private entry<TData>(key: QueryKey): QueryEntry<TData> {
    const hash = hashQueryKey(key);
    let entry = this.entries.get(hash) as QueryEntry<TData> | undefined;
    if (!entry) {
      entry = { key, snapshot: IDLE as QuerySnapshot<TData>, listeners: new Set(), requestId: 0, cacheTime: 5 * 60_000 };
      this.entries.set(hash, entry);
      this.trimCache(hash);
    }
    return entry;
  }

  getSnapshot<TData>(key: QueryKey): QuerySnapshot<TData> {
    const entry = this.entries.get(hashQueryKey(key)) as QueryEntry<TData> | undefined;
    if (!entry) return IDLE as QuerySnapshot<TData>;
    if (!entry.promise && entry.snapshot.updatedAt > 0 && Date.now() - entry.snapshot.updatedAt > entry.cacheTime) {
      this.entries.delete(hashQueryKey(key));
      return IDLE as QuerySnapshot<TData>;
    }
    return entry.snapshot;
  }

  subscribe(key: QueryKey, listener: () => void): () => void {
    const entry = this.entry(key);
    entry.listeners.add(listener);
    return () => {
      entry.listeners.delete(listener);
      // A query shared by several components stays active until its final
      // observer leaves. This aborts obsolete work on key change/unmount.
      if (entry.listeners.size === 0 && entry.promise) {
        entry.requestId += 1;
        entry.controller?.abort();
        delete entry.controller;
        delete entry.promise;
        this.publish(entry, {
          ...entry.snapshot,
          status: entry.snapshot.data === undefined ? "idle" : entry.snapshot.status,
          isFetching: false,
        });
      }
    };
  }

  private publish<TData>(entry: QueryEntry<TData>, snapshot: QuerySnapshot<TData>): void {
    entry.snapshot = Object.freeze(snapshot);
    entry.listeners.forEach((listener) => listener());
  }

  async fetchQuery<TData>(options: FetchQueryOptions<TData>): Promise<TData> {
    const { queryKey, queryFn } = options;
    const entry = this.entry<TData>(queryKey);
    const staleTime = Math.max(0, options.staleTime ?? 0);
    const cacheTime = Math.max(staleTime, options.cacheTime ?? 5 * 60_000);
    entry.cacheTime = cacheTime;
    const current = entry.snapshot;
    if (current.status === "success" && Date.now() - current.updatedAt <= staleTime) return current.data as TData;
    if (entry.promise) return entry.promise;

    const controller = new AbortController();
    const requestId = ++entry.requestId;
    entry.controller = controller;
    this.publish(entry, { ...current, status: current.data === undefined ? "loading" : current.status, error: undefined, isFetching: true });

    const retryCount = Math.max(0, Math.floor(options.retry ?? 0));
    const retryDelay = options.retryDelay ?? 300;
    const run = async (): Promise<TData> => {
      let attempt = 0;
      while (true) {
        if (controller.signal.aborted) throw new DOMException("The query was aborted.", "AbortError");
        try {
          return await queryFn({ signal: controller.signal, queryKey });
        } catch (error) {
          if (controller.signal.aborted || attempt >= retryCount) throw error;
          attempt += 1;
          const delay = typeof retryDelay === "function" ? retryDelay(attempt) : retryDelay * 2 ** (attempt - 1);
          await new Promise<void>((resolve, reject) => {
            const timer = setTimeout(resolve, Math.max(0, delay));
            controller.signal.addEventListener("abort", () => {
              clearTimeout(timer);
              reject(new DOMException("The query was aborted.", "AbortError"));
            }, { once: true });
          });
        }
      }
    };

    const promise = run().then((data) => {
      if (entry.requestId === requestId && !controller.signal.aborted) {
        this.publish(entry, { status: "success", data, error: undefined, isFetching: false, updatedAt: Date.now() });
      }
      return data;
    }).catch((error: unknown) => {
      if (entry.requestId === requestId) {
        this.publish(entry, { status: "error", data: entry.snapshot.data, error, isFetching: false, updatedAt: entry.snapshot.updatedAt });
      }
      throw error;
    }).finally(() => {
      if (entry.requestId === requestId) {
        delete entry.promise;
        delete entry.controller;
      }
    });
    entry.promise = promise;
    return promise;
  }

  setQueryData<TData>(key: QueryKey, updater: TData | ((previous: TData | undefined) => TData)): TData {
    const entry = this.entry<TData>(key);
    const data = typeof updater === "function" ? (updater as (previous: TData | undefined) => TData)(entry.snapshot.data) : updater;
    entry.controller?.abort();
    entry.requestId += 1;
    delete entry.promise;
    delete entry.controller;
    this.publish(entry, { status: "success", data, error: undefined, isFetching: false, updatedAt: Date.now() });
    return data;
  }

  invalidateQueries(prefix: QueryKey = []): void {
    for (const entry of this.entries.values()) {
      if (isPrefix(prefix, entry.key)) {
        this.publish(entry, { ...entry.snapshot, updatedAt: 0 });
      }
    }
  }

  cancelQueries(prefix: QueryKey = []): void {
    for (const entry of this.entries.values()) {
      if (isPrefix(prefix, entry.key)) {
        entry.requestId += 1;
        entry.controller?.abort();
        delete entry.controller;
        delete entry.promise;
        this.publish(entry, { ...entry.snapshot, isFetching: false, status: entry.snapshot.data === undefined ? "idle" : entry.snapshot.status });
      }
    }
  }

  removeQueries(prefix: QueryKey = []): void {
    for (const [hash, entry] of this.entries) {
      if (isPrefix(prefix, entry.key)) {
        entry.requestId += 1;
        entry.controller?.abort();
        this.entries.delete(hash);
        entry.listeners.forEach((listener) => listener());
      }
    }
  }

  clear(): void {
    this.removeQueries([]);
  }
}

export interface UseAsyncQueryOptions<TData> extends FetchQueryOptions<TData> {
  enabled?: boolean;
}

export interface UseAsyncQueryResult<TData> extends QuerySnapshot<TData> {
  refetch: () => Promise<TData>;
}

export function useAsyncQuery<TData>(client: QueryClient, options: UseAsyncQueryOptions<TData>): UseAsyncQueryResult<TData> {
  const hash = hashQueryKey(options.queryKey);
  const key = useMemo(() => options.queryKey, [hash]);
  const latestOptions = useRef(options);
  latestOptions.current = options;
  const subscribe = useCallback((listener: () => void) => client.subscribe(key, listener), [client, hash]);
  const getSnapshot = useCallback(() => client.getSnapshot<TData>(key), [client, hash]);
  const getServerSnapshot = useCallback(() => IDLE as QuerySnapshot<TData>, []);
  const snapshot = useSyncExternalStore(subscribe, getSnapshot, getServerSnapshot);

  useEffect(() => {
    const current = latestOptions.current;
    if (current.enabled === false) return;
    void client.fetchQuery({ ...current, queryKey: key }).catch(() => undefined);
  }, [client, hash, options.enabled, options.staleTime, options.cacheTime, options.retry, options.retryDelay]);

  const refetch = () => {
    const current = latestOptions.current;
    client.invalidateQueries(key);
    return client.fetchQuery({ ...current, queryKey: key, staleTime: 0 });
  };
  return { ...snapshot, refetch };
}
