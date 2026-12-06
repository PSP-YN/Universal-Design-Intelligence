"use client";

import { useEffect, useMemo, useRef, useState, type ReactNode } from "react";
import { Pagination } from "./Pagination.js";

export interface DataTableColumn<T> {
  key: string;
  header: string;
  render: (row: T) => ReactNode;
  align?: "start" | "center" | "end";
  sortable?: boolean;
  sortValue?: (row: T) => string | number;
  searchValue?: (row: T) => string;
  /** Render a per-column text filter. Uses searchValue, then sortValue as its accessor. */
  filterable?: boolean;
  filterPlaceholder?: string;
}
export interface DataTableBulkAction<T> {
  id: string;
  label: string;
  onSelect: (selectedRows: T[]) => void;
  disabled?: boolean;
}
export interface DataTableSort {
  key: string;
  direction: SortDirection;
}
export interface DataTableProps<T> {
  columns: DataTableColumn<T>[];
  rows: T[];
  getRowKey: (row: T) => string;
  caption: string;
  emptyMessage?: string;
  searchable?: boolean;
  searchPlaceholder?: string;
  searchLabel?: string;
  getSearchText?: (row: T) => string;
  pageSize?: number;
  initialPageSize?: number;
  pageSizeOptions?: number[];
  loading?: boolean;
  loadingMessage?: string;
  error?: string;
  selectable?: boolean;
  selectedRowKeys?: string[];
  onSelectionChange?: (selectedKeys: string[], selectedRows: T[]) => void;
  bulkActions?: DataTableBulkAction<T>[];
  /** Enable server-owned pagination. rows must contain only the requested page. */
  manualPagination?: boolean;
  /** Zero-based page index for manual pagination. */
  pageIndex?: number;
  /** Total number of pages returned by the server. */
  pageCount?: number;
  /** Total matching records, used for the result range. */
  totalRowCount?: number;
  onPageChange?: (pageIndex: number) => void;
  onPageSizeChange?: (pageSize: number) => void;
  /** Enable server-owned sorting; sort state is controlled by the parent. */
  manualSorting?: boolean;
  sortState?: DataTableSort | null;
  onSortChange?: (sort: DataTableSort | null) => void;
  /** Enable server-owned filtering; filter query is controlled by the parent. */
  manualFiltering?: boolean;
  filterQuery?: string;
  onFilterChange?: (query: string) => void;
  /** Per-column filter values, keyed by DataTableColumn.key. */
  columnFilters?: Record<string, string>;
  onColumnFiltersChange?: (filters: Record<string, string>) => void;
  /** Let the server own per-column filtering. */
  manualColumnFiltering?: boolean;
  /** Resolve selected rows beyond the current page for server-wide selection. */
  getSelectedRows?: (selectedKeys: string[]) => T[];
}

type SortDirection = "ascending" | "descending";

function compareValues(a: string | number, b: string | number): number {
  if (typeof a === "number" && typeof b === "number") return a - b;
  return String(a).localeCompare(String(b), undefined, { numeric: true, sensitivity: "base" });
}

export function DataTable<T>({
  columns, rows, getRowKey, caption, emptyMessage = "No records to display.",
  searchable = false, searchPlaceholder = "Search records…", searchLabel = "Search records",
  getSearchText, pageSize, initialPageSize = 10, pageSizeOptions = [10, 25, 50],
  loading = false, loadingMessage = "Loading records…", error,
  selectable = false, selectedRowKeys, onSelectionChange, bulkActions = [],
  manualPagination = false, pageIndex = 0, pageCount = 1, totalRowCount,
  onPageChange, onPageSizeChange, manualSorting = false, sortState,
  onSortChange, manualFiltering = false, filterQuery, onFilterChange,
  columnFilters, onColumnFiltersChange, manualColumnFiltering = false, getSelectedRows,
}: DataTableProps<T>) {
  const [query, setQuery] = useState("");
  const [sort, setSort] = useState<DataTableSort | null>(null);
  const [internalPageSize, setInternalPageSize] = useState(initialPageSize);
  const [page, setPage] = useState(1);
  const [internalSelectedKeys, setInternalSelectedKeys] = useState<string[]>([]);
  const [internalColumnFilters, setInternalColumnFilters] = useState<Record<string, string>>({});
  const activeColumnFilters = columnFilters ?? internalColumnFilters;
  const selectAllRef = useRef<HTMLInputElement>(null);
  const selectionIsControlled = selectedRowKeys !== undefined;
  const selectedKeys = selectedRowKeys ?? internalSelectedKeys;
  const effectivePageSize = pageSize ?? internalPageSize;
  const activeQuery = manualFiltering ? (filterQuery ?? "") : query;
  const activeSort = manualSorting ? (sortState ?? null) : sort;
  const safePageIndex = manualPagination ? Math.max(0, pageIndex) : Math.max(0, page - 1);

  const filteredRows = useMemo(() => rows.filter((row) => {
    if (!manualFiltering) {
      const normalized = query.trim().toLocaleLowerCase();
      if (normalized) {
        const searchableText = getSearchText
          ? getSearchText(row)
          : columns.map((column) => column.searchValue?.(row) ?? column.sortValue?.(row) ?? "").join(" ");
        if (!searchableText.toLocaleLowerCase().includes(normalized)) return false;
      }
    }
    if (!manualColumnFiltering) {
      for (const column of columns) {
        const filter = activeColumnFilters[column.key]?.trim().toLocaleLowerCase();
        if (!column.filterable || !filter) continue;
        const value = column.searchValue?.(row) ?? column.sortValue?.(row) ?? "";
        if (!String(value).toLocaleLowerCase().includes(filter)) return false;
      }
    }
    return true;
  }), [rows, query, columns, getSearchText, manualFiltering, manualColumnFiltering, activeColumnFilters]);

  const sortedRows = useMemo(() => {
    if (manualSorting || !activeSort) return filteredRows;
    const column = columns.find((item) => item.key === activeSort.key);
    if (!column?.sortValue) return filteredRows;
    return [...filteredRows].sort((a, b) => {
      const result = compareValues(column.sortValue!(a), column.sortValue!(b));
      return activeSort.direction === "ascending" ? result : -result;
    });
  }, [filteredRows, activeSort, columns, manualSorting]);

  const localTotalPages = effectivePageSize > 0 ? Math.max(1, Math.ceil(sortedRows.length / effectivePageSize)) : 1;
  const totalPages = manualPagination ? Math.max(1, pageCount) : localTotalPages;
  const safePage = manualPagination
    ? Math.min(safePageIndex + 1, totalPages)
    : Math.min(page, totalPages);
  const visibleRows = manualPagination
    ? rows
    : effectivePageSize > 0
      ? sortedRows.slice((safePage - 1) * effectivePageSize, safePage * effectivePageSize)
      : sortedRows;
  const resultCount = manualPagination ? (totalRowCount ?? rows.length) : sortedRows.length;
  const rangeStart = resultCount === 0 ? 0 : (safePage - 1) * effectivePageSize + 1;
  const rangeEnd = manualPagination
    ? Math.min(safePage * effectivePageSize, resultCount)
    : Math.min(safePage * effectivePageSize, resultCount);

  const visibleKeys = visibleRows.map(getRowKey);
  const selectedVisibleCount = visibleKeys.filter((key) => selectedKeys.includes(key)).length;
  const allVisibleSelected = visibleKeys.length > 0 && selectedVisibleCount === visibleKeys.length;
  const someVisibleSelected = selectedVisibleCount > 0 && !allVisibleSelected;
  const selectedRows = getSelectedRows?.(selectedKeys) ?? rows.filter((row) => selectedKeys.includes(getRowKey(row)));

  useEffect(() => {
    if (selectAllRef.current) selectAllRef.current.indeterminate = someVisibleSelected;
  }, [someVisibleSelected]);

  function updateSelection(nextKeys: string[]) {
    const uniqueKeys = [...new Set(nextKeys)];
    if (!selectionIsControlled) setInternalSelectedKeys(uniqueKeys);
    onSelectionChange?.(uniqueKeys, getSelectedRows?.(uniqueKeys) ?? rows.filter((row) => uniqueKeys.includes(getRowKey(row))));
  }

  function toggleRowSelection(key: string) {
    updateSelection(selectedKeys.includes(key)
      ? selectedKeys.filter((item) => item !== key)
      : [...selectedKeys, key]);
  }

  function toggleVisibleSelection() {
    updateSelection(allVisibleSelected
      ? selectedKeys.filter((key) => !visibleKeys.includes(key))
      : [...selectedKeys, ...visibleKeys.filter((key) => !selectedKeys.includes(key))]);
  }

  function changePage(nextPage: number) {
    if (manualPagination) onPageChange?.(nextPage - 1);
    else setPage(nextPage);
  }

  function changePageSize(nextSize: number) {
    if (manualPagination) onPageSizeChange?.(nextSize);
    else setInternalPageSize(nextSize);
    if (!manualPagination) setPage(1);
  }

  function changeQuery(nextQuery: string) {
    if (manualFiltering) onFilterChange?.(nextQuery);
    else { setQuery(nextQuery); setPage(1); }
  }

  function changeColumnFilter(key: string, value: string) {
    const next = { ...activeColumnFilters, [key]: value };
    if (!value) delete next[key];
    if (columnFilters === undefined) setInternalColumnFilters(next);
    onColumnFiltersChange?.(next);
    if (!manualPagination) setPage(1);
  }

  function changeSort(key: string) {
    const nextSort = activeSort?.key === key
      ? { key, direction: activeSort.direction === "ascending" ? "descending" as const : "ascending" as const }
      : { key, direction: "ascending" as const };
    if (manualSorting) onSortChange?.(nextSort);
    else { setSort(nextSort); setPage(1); }
  }

  return (
    <section className="udi-data-table" aria-label={caption}>
      {searchable ? (
        <div className="udi-data-table__toolbar">
          <label className="udi-data-table__search-label">
            <span>{searchLabel}</span>
            <input className="udi-input" type="search" value={activeQuery} placeholder={searchPlaceholder}
              onChange={(event) => changeQuery(event.target.value)} />
          </label>
          {(manualPagination || pageSize === undefined) && pageSizeOptions.length > 0 ? (
            <label className="udi-data-table__page-size">
              <span>Rows per page</span>
              <select className="udi-select" value={effectivePageSize}
                onChange={(event) => changePageSize(Number(event.target.value))}>
                {pageSizeOptions.filter((size) => size > 0).map((size) => <option key={size} value={size}>{size}</option>)}
              </select>
            </label>
          ) : null}
        </div>
      ) : null}
      {selectable && selectedKeys.length > 0 ? (
        <div className="udi-data-table__selection-toolbar" aria-live="polite">
          <span>{selectedKeys.length} selected</span>
          {bulkActions.map((action) => <button key={action.id} type="button" className="udi-data-table__bulk-action"
            disabled={action.disabled || selectedRows.length === 0} onClick={() => action.onSelect(selectedRows)}>{action.label}</button>)}
          <button type="button" className="udi-data-table__clear-selection" onClick={() => updateSelection([])}>Clear selection</button>
        </div>
      ) : null}
      {error ? <p className="udi-data-table__error" role="alert">{error}</p> : null}
      {columns.some((column) => column.filterable) ? (
        <div className="udi-data-table__column-filters" role="group" aria-label={caption + " column filters"}>
          {columns.filter((column) => column.filterable).map((column) => <label key={column.key}>
            <span>{column.header}</span>
            <input className="udi-input" type="search"
              aria-label={`Filter ${column.header}`}
              placeholder={column.filterPlaceholder ?? `Filter ${column.header}`}
              value={activeColumnFilters[column.key] ?? ""}
              onChange={(event) => changeColumnFilter(column.key, event.target.value)} />
          </label>)}
        </div>
      ) : null}
      <div
        className="udi-table-wrap"
        role="region"
        aria-label={"Scrollable table: " + caption}
        tabIndex={0}
        aria-busy={loading}
        onKeyDown={(event) => {
          if (event.target !== event.currentTarget) return;
          if (event.key === "ArrowRight" || event.key === "ArrowLeft") {
            event.preventDefault();
            event.currentTarget.scrollBy({ left: event.key === "ArrowRight" ? 120 : -120, behavior: "auto" });
          }
        }}
      >
        <p className="udi-table__scroll-hint">Scroll horizontally to view all columns</p>
        <table className="udi-table">
          <caption>{caption}</caption>
          <thead><tr>{selectable ? <th scope="col" className="udi-table__selection"><input ref={selectAllRef} type="checkbox"
            aria-label={"Select all visible " + caption.toLocaleLowerCase()} checked={allVisibleSelected} disabled={visibleKeys.length === 0 || loading}
            onChange={toggleVisibleSelection} /></th> : null}{columns.map((column) => {
            const direction = activeSort?.key === column.key ? activeSort.direction : undefined;
            return <th key={column.key} scope="col" aria-sort={direction}
              className={column.align ? "udi-table__" + column.align : undefined}>
              {column.sortable && (manualSorting || column.sortValue) ? (
                <button type="button" className="udi-table__sort" onClick={() => changeSort(column.key)}>
                  {column.header}<span aria-hidden="true">{direction === "ascending" ? " ↑" : direction === "descending" ? " ↓" : " ↕"}</span>
                  <span className="udi-visually-hidden">{direction ? " sorted " + direction : " not sorted"}</span>
                </button>
              ) : column.header}
            </th>;
          })}</tr></thead>
          <tbody>
            {loading ? <tr><td colSpan={columns.length + (selectable ? 1 : 0)} className="udi-table__empty" role="status">{loadingMessage}</td></tr>
              : visibleRows.length === 0 ? <tr><td colSpan={columns.length + (selectable ? 1 : 0)} className="udi-table__empty">{error ? "Records could not be loaded." : (activeQuery || Object.values(activeColumnFilters).some((value) => value.trim())) ? "No matching records." : emptyMessage}</td></tr>
              : visibleRows.map((row) => <tr key={getRowKey(row)}>{selectable ? <td className="udi-table__selection"><input type="checkbox"
                aria-label={"Select " + caption.toLocaleLowerCase() + " row " + getRowKey(row)} checked={selectedKeys.includes(getRowKey(row))}
                onChange={() => toggleRowSelection(getRowKey(row))} /></td> : null}{columns.map((column) =>
                <td key={column.key} className={column.align ? "udi-table__" + column.align : undefined}>{column.render(row)}</td>)}</tr>)}
          </tbody>
        </table>
      </div>
      {!loading && !error ? (
        <div className="udi-data-table__footer">
          <p className="udi-data-table__count" aria-live="polite">
            {resultCount === 0 ? "0 records" : "Showing " + rangeStart + "–" + rangeEnd + " of " + resultCount + " records"}
          </p>
          <Pagination currentPage={safePage} totalPages={totalPages} onPageChange={changePage} label={caption + " pages"} />
        </div>
      ) : null}
    </section>
  );
}
