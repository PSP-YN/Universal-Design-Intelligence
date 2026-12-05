import { useCallback, useEffect, useMemo, useState } from "react";
import type { DataTableSort } from "./DataTable.js";

export interface UrlTableState {
  query: string;
  pageIndex: number;
  pageSize: number;
  sort: DataTableSort | null;
}

export interface UrlTableParamNames {
  query: string;
  page: string;
  pageSize: string;
  sort: string;
  direction: string;
}

export interface UrlTableStateOptions {
  defaultPageSize?: number;
  pageSizes?: number[];
  sortKeys?: string[];
  paramNames?: Partial<UrlTableParamNames>;
}

export type UrlTableHistoryMode = "push" | "replace";

const DEFAULT_PARAMS: UrlTableParamNames = {
  query: "q",
  page: "page",
  pageSize: "pageSize",
  sort: "sort",
  direction: "direction",
};

function positiveInteger(value: string | null, fallback: number): number {
  if (!value || !/^\d+$/.test(value)) return fallback;
  const parsed = Number(value);
  return Number.isSafeInteger(parsed) && parsed > 0 ? parsed : fallback;
}

function normalizedOptions(options: UrlTableStateOptions = {}) {
  const defaultPageSize = Number.isSafeInteger(options.defaultPageSize) && (options.defaultPageSize ?? 0) > 0
    ? options.defaultPageSize!
    : 10;
  const pageSizes = options.pageSizes?.filter((size) => Number.isSafeInteger(size) && size > 0);
  const allowedPageSizes = pageSizes?.length ? [...new Set(pageSizes)] : undefined;
  const paramNames = { ...DEFAULT_PARAMS, ...options.paramNames };
  return { defaultPageSize, allowedPageSizes, sortKeys: options.sortKeys ? new Set(options.sortKeys) : undefined, paramNames };
}

function normalizeState(state: UrlTableState, options: ReturnType<typeof normalizedOptions>): UrlTableState {
  const requestedPageSize = Number.isSafeInteger(state.pageSize) && state.pageSize > 0
    ? state.pageSize
    : options.defaultPageSize;
  const pageSize = options.allowedPageSizes && !options.allowedPageSizes.includes(requestedPageSize)
    ? options.defaultPageSize
    : requestedPageSize;
  const sort = state.sort
    && (state.sort.direction === "ascending" || state.sort.direction === "descending")
    && (!options.sortKeys || options.sortKeys.has(state.sort.key))
    ? state.sort
    : null;
  return {
    query: typeof state.query === "string" ? state.query : "",
    pageIndex: Number.isSafeInteger(state.pageIndex) && state.pageIndex > 0 ? state.pageIndex : 0,
    pageSize,
    sort,
  };
}

function readState(params: URLSearchParams, options: ReturnType<typeof normalizedOptions>): UrlTableState {
  const pageSizeValue = positiveInteger(params.get(options.paramNames.pageSize), options.defaultPageSize);
  const pageSize = options.allowedPageSizes && !options.allowedPageSizes.includes(pageSizeValue)
    ? options.defaultPageSize
    : pageSizeValue;
  const page = positiveInteger(params.get(options.paramNames.page), 1);
  const query = params.get(options.paramNames.query) ?? "";
  const sortKey = params.get(options.paramNames.sort);
  const direction = params.get(options.paramNames.direction);
  const validSort = Boolean(sortKey)
    && (!options.sortKeys || options.sortKeys.has(sortKey!))
    && (direction === "ascending" || direction === "descending");
  return {
    query,
    pageIndex: page - 1,
    pageSize,
    sort: validSort ? { key: sortKey!, direction: direction as "ascending" | "descending" } : null,
  };
}

export function parseTableUrlState(search: string, options: UrlTableStateOptions = {}): UrlTableState {
  return readState(new URLSearchParams(search.startsWith("?") ? search.slice(1) : search), normalizedOptions(options));
}

export function writeTableUrlState(url: URL, state: UrlTableState, options: UrlTableStateOptions = {}): URL {
  const config = normalizedOptions(options);
  const next = new URL(url.href);
  const { query, pageIndex, pageSize, sort } = normalizeState(state, config);
  const names = config.paramNames;
  if (query) next.searchParams.set(names.query, query);
  else next.searchParams.delete(names.query);
  if (pageIndex > 0) next.searchParams.set(names.page, String(Math.floor(pageIndex) + 1));
  else next.searchParams.delete(names.page);
  if (pageSize !== config.defaultPageSize) next.searchParams.set(names.pageSize, String(pageSize));
  else next.searchParams.delete(names.pageSize);
  if (sort && (!config.sortKeys || config.sortKeys.has(sort.key))) {
    next.searchParams.set(names.sort, sort.key);
    next.searchParams.set(names.direction, sort.direction);
  } else {
    next.searchParams.delete(names.sort);
    next.searchParams.delete(names.direction);
  }
  return next;
}

/**
 * Synchronizes table query, zero-based page index, page size and sort state with
 * the current URL. Unrelated query parameters and the URL hash are preserved.
 * The first client effect reads the URL so server rendering stays deterministic.
 */
export function useUrlTableState(options: UrlTableStateOptions = {}) {
  const optionsKey = [
    options.defaultPageSize ?? 10,
    options.pageSizes?.join(",") ?? "",
    options.sortKeys?.join(",") ?? "",
    options.paramNames?.query ?? "",
    options.paramNames?.page ?? "",
    options.paramNames?.pageSize ?? "",
    options.paramNames?.sort ?? "",
    options.paramNames?.direction ?? "",
  ].join("|");
  const config = useMemo(() => normalizedOptions(options), [optionsKey]);
  const [state, setState] = useState<UrlTableState>(() => ({
    query: "",
    pageIndex: 0,
    pageSize: config.defaultPageSize,
    sort: null,
  }));

  const readCurrentUrl = useCallback(() => {
    if (typeof window === "undefined") return;
    setState(readState(new URLSearchParams(window.location.search), config));
  }, [config]);

  useEffect(() => {
    readCurrentUrl();
    window.addEventListener("popstate", readCurrentUrl);
    return () => window.removeEventListener("popstate", readCurrentUrl);
  }, [readCurrentUrl]);

  const updateState = useCallback((patch: Partial<UrlTableState>, mode: UrlTableHistoryMode = "push") => {
    const nextState = normalizeState({ ...state, ...patch }, config);
    if (typeof window !== "undefined") {
      const nextUrl = writeTableUrlState(new URL(window.location.href), nextState, options);
      const method = mode === "replace" ? "replaceState" : "pushState";
      window.history[method](window.history.state, "", nextUrl);
    }
    setState(nextState);
  }, [state, config]);

  const resetState = useCallback((mode: UrlTableHistoryMode = "push") => {
    updateState({ query: "", pageIndex: 0, pageSize: config.defaultPageSize, sort: null }, mode);
  }, [config.defaultPageSize, updateState]);

  return { state, updateState, resetState };
}
