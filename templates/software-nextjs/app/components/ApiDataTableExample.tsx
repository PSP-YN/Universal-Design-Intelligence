"use client";

import { useMemo, useState } from "react";
import { Button, Card, DataTable, QueryClient, TextField, useAsyncQuery } from "@udi/react";

type Project = { id: string; name: string; owner: string; status: string; updated: string };
type ProjectPage = { data: Project[]; page: number; pageSize: number; totalRowCount: number; pageCount: number };
const client = new QueryClient({ maxEntries: 64 });

export function ApiDataTableExample() {
  const [query, setQuery] = useState("");
  const [page, setPage] = useState(0);
  const [pageSize, setPageSize] = useState(10);
  const [sort, setSort] = useState<{ key: string; direction: "ascending" | "descending" } | null>({ key: "updated", direction: "descending" });
  const queryKey = useMemo(() => ["api-projects", query, page, pageSize, sort?.key ?? "updated", sort?.direction ?? "descending"] as const, [query, page, pageSize, sort]);
  const result = useAsyncQuery<ProjectPage>(client, {
    queryKey,
    queryFn: async ({ signal }) => {
      const params = new URLSearchParams({ q: query, page: String(page + 1), pageSize: String(pageSize), sort: sort?.key ?? "updated", direction: sort?.direction ?? "descending" });
      const response = await fetch(`/api/projects?${params}`, { signal });
      if (!response.ok) throw new Error(`Request failed (${response.status})`);
      return response.json() as Promise<ProjectPage>;
    },
    staleTime: 10_000,
    cacheTime: 60_000,
    retry: 1,
  });
  const data = result.data;

  return <Card>
    <div className="lab-stack">
      <TextField label="Search projects" value={query} onChange={(event) => { setQuery(event.target.value); setPage(0); }} placeholder="Search ID, project, owner or status" hint="Search is sent to the example API; requests are cancelled when the query changes." />
      {result.isFetching ? <p role="status">{data ? "Updating results…" : "Loading projects…"}</p> : null}
      {result.status === "error" ? <div role="alert"><p>Could not load projects: {String(result.error)}</p><Button onClick={() => { void result.refetch().catch(() => undefined); }}>Retry</Button></div> : null}
      {data ? <DataTable caption="Projects from the example API" rows={data.data} getRowKey={(row) => row.id} columns={[
        { key: "id", header: "ID", sortable: true, render: (row) => row.id },
        { key: "name", header: "Project", sortable: true, render: (row) => row.name },
        { key: "owner", header: "Owner", sortable: true, render: (row) => row.owner },
        { key: "status", header: "Status", sortable: true, render: (row) => row.status },
        { key: "updated", header: "Updated", sortable: true, render: (row) => row.updated },
      ]} manualFiltering filterQuery={query} onFilterChange={(value) => { setQuery(value); setPage(0); }} manualSorting sortState={sort} onSortChange={(value) => { setSort(value); setPage(0); }} manualPagination pageIndex={data.page - 1} pageCount={data.pageCount} totalRowCount={data.totalRowCount} pageSize={data.pageSize} onPageChange={setPage} onPageSizeChange={(value) => { setPageSize(value); setPage(0); }} pageSizeOptions={[10, 25, 50]} /> : null}
      <p className="lab-note">Real HTTP requests to the local Next.js route handler. The API validates page bounds, page sizes, search length, sort allowlists and query parameter names. Data is static demonstration data; authentication and database authorization are not implemented.</p>
    </div>
  </Card>;
}
