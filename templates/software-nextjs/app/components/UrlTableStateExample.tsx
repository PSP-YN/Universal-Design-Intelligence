"use client";

import { Button, Card, DataTable, useUrlTableState } from "@udi/react";

const projects = [
  { id: "PRJ-01", name: "Open project workspace", createdAt: "2026-10-12" },
  { id: "PRJ-02", name: "Design system refresh", createdAt: "2026-10-18" },
  { id: "PRJ-03", name: "Open research archive", createdAt: "2026-11-02" },
  { id: "PRJ-04", name: "Accessibility review", createdAt: "2026-11-09" },
  { id: "PRJ-05", name: "Customer onboarding", createdAt: "2026-11-15" },
  { id: "PRJ-06", name: "Operations dashboard", createdAt: "2026-11-21" },
];

export function UrlTableStateExample() {
  const { state, updateState, resetState } = useUrlTableState({
    defaultPageSize: 25,
    pageSizes: [10, 25, 50],
    sortKeys: ["name", "createdAt"],
  });
  const filtered = projects.filter((project) => (project.name + " " + project.id).toLocaleLowerCase().includes(state.query.toLocaleLowerCase()));
  const sorted = [...filtered].sort((a, b) => {
    if (!state.sort) return 0;
    const result = a[state.sort.key as "name" | "createdAt"].localeCompare(b[state.sort.key as "name" | "createdAt"]);
    return state.sort.direction === "ascending" ? result : -result;
  });
  const pageCount = Math.max(1, Math.ceil(sorted.length / state.pageSize));
  const safePageIndex = Math.min(state.pageIndex, pageCount - 1);
  const visibleRows = sorted.slice(safePageIndex * state.pageSize, (safePageIndex + 1) * state.pageSize);

  return (
    <Card>
      <div className="lab-stack">
        <p><strong>Current URL-backed state</strong></p>
        <dl>
          <dt>Search query</dt><dd>{state.query || "None"}</dd>
          <dt>Page (zero-based internally)</dt><dd>{state.pageIndex}</dd>
          <dt>Rows per page</dt><dd>{state.pageSize}</dd>
          <dt>Sort</dt><dd>{state.sort ? state.sort.key + " · " + state.sort.direction : "None"}</dd>
        </dl>
        <div className="udi-cluster">
          <Button onClick={() => updateState({ query: "open", pageIndex: 0 })}>Set search</Button>
          <Button variant="secondary" onClick={() => updateState({ pageIndex: state.pageIndex + 1 })}>Next page</Button>
          <Button variant="secondary" onClick={() => updateState({ sort: { key: "name", direction: "ascending" }, pageIndex: 0 })}>Sort by name</Button>
          <Button variant="secondary" onClick={() => resetState()}>Reset</Button>
        </div>
        <DataTable
          caption="URL-synchronized project records"
          rows={visibleRows}
          getRowKey={(project) => project.id}
          columns={[
            { key: "name", header: "Project", sortable: true, render: (project) => project.name },
            { key: "createdAt", header: "Created", sortable: true, render: (project) => project.createdAt },
          ]}
          searchable
          manualFiltering
          filterQuery={state.query}
          onFilterChange={(query) => updateState({ query, pageIndex: 0 }, "replace")}
          manualSorting
          sortState={state.sort}
          onSortChange={(sort) => updateState({ sort, pageIndex: 0 })}
          manualPagination
          pageIndex={safePageIndex}
          pageCount={pageCount}
          totalRowCount={sorted.length}
          pageSize={state.pageSize}
          onPageChange={(pageIndex) => updateState({ pageIndex })}
          onPageSizeChange={(pageSize) => updateState({ pageSize, pageIndex: 0 })}
          pageSizeOptions={[10, 25, 50]}
        />
        <p className="lab-note">The table is now connected to URL state. Search uses replace history to avoid one history entry per keystroke; sorting and pagination create navigable history entries. Refresh restores the view, and browser Back/Forward restores previous table state. Existing unrelated URL parameters and fragments are retained.</p>
      </div>
    </Card>
  );
}
