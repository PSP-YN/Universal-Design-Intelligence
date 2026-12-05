"use client";

import { useState } from "react";
import { Button, Card, QueryClient, useAsyncQuery } from "@udi/react";

const queryClient = new QueryClient({ maxEntries: 32 });

export function AsyncQueryExample() {
  const [run, setRun] = useState(0);
  const query = useAsyncQuery(queryClient, {
    queryKey: ["udi-demo", "service-health", run],
    queryFn: async ({ signal }) => {
      await new Promise<void>((resolve, reject) => {
        const timer = setTimeout(resolve, 450);
        const abort = () => {
          clearTimeout(timer);
          reject(new DOMException("Request aborted", "AbortError"));
        };
        signal.addEventListener("abort", abort, { once: true });
      });
      return { service: "Design intelligence API", checkedAt: new Date().toLocaleTimeString(), latency: 42 + run * 3 };
    },
    staleTime: 15_000,
    cacheTime: 60_000,
    retry: 1,
    retryDelay: 100,
  });

  return (
    <Card>
      <div className="lab-stack" aria-live="polite">
        <p><strong>Query state:</strong> {query.status}</p>
        {query.isFetching ? <p role="status">{query.data ? "Refreshing cached data…" : "Loading simulated service data…"}</p> : null}
        {query.status === "error" ? <p role="alert">The simulated request failed: {String(query.error)}</p> : null}
        {query.data ? (
          <div>
            <p><strong>{query.data.service}</strong></p>
            <p className="lab-note">Last checked {query.data.checkedAt} · {query.data.latency} ms simulated latency</p>
          </div>
        ) : null}
        <div className="udi-cluster">
          <Button onClick={() => setRun((value) => value + 1)}>Run a new query</Button>
          <Button variant="secondary" onClick={() => { void query.refetch().catch(() => undefined); }}>Refetch current key</Button>
        </div>
        <p className="lab-note">This local example demonstrates hook state, stale-while-refresh behavior, bounded cache settings and explicit refetch. It does not call a real API.</p>
      </div>
    </Card>
  );
}
