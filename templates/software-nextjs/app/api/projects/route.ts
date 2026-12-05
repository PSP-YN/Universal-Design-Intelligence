import { NextResponse } from "next/server";

const records = [
  { id: "UDI-101", name: "Accessible navigation", owner: "Alex Morgan", status: "Ready", updated: "2026-12-04" },
  { id: "UDI-102", name: "Billing experience", owner: "Sam Rivera", status: "In review", updated: "2026-12-03" },
  { id: "UDI-103", name: "Customer portal", owner: "Jordan Lee", status: "In progress", updated: "2026-12-02" },
  { id: "UDI-104", name: "Design token migration", owner: "Taylor Chen", status: "Ready", updated: "2026-12-01" },
  { id: "UDI-105", name: "Keyboard audit", owner: "Alex Morgan", status: "In review", updated: "2026-11-30" },
  { id: "UDI-106", name: "Mobile navigation", owner: "Sam Rivera", status: "In progress", updated: "2026-11-29" },
  { id: "UDI-107", name: "Reporting dashboard", owner: "Jordan Lee", status: "Blocked", updated: "2026-11-28" },
  { id: "UDI-108", name: "Help center", owner: "Taylor Chen", status: "Ready", updated: "2026-11-27" },
  { id: "UDI-109", name: "Account settings", owner: "Alex Morgan", status: "In progress", updated: "2026-11-26" },
  { id: "UDI-110", name: "Search experience", owner: "Sam Rivera", status: "In review", updated: "2026-11-25" },
  { id: "UDI-111", name: "Team permissions", owner: "Jordan Lee", status: "Ready", updated: "2026-11-24" },
  { id: "UDI-112", name: "Audit export", owner: "Taylor Chen", status: "Blocked", updated: "2026-11-23" },
];
const sortKeys = ["id", "name", "owner", "status", "updated"] as const;
type SortKey = (typeof sortKeys)[number];

export function GET(request: Request) {
  const params = new URL(request.url).searchParams;
  const pageRaw = params.get("page") ?? "1";
  const sizeRaw = params.get("pageSize") ?? "10";
  const page = Number(pageRaw);
  const requestedSize = Number(sizeRaw);
  const query = (params.get("q") ?? "").trim();
  const sortRaw = params.get("sort") ?? "updated";
  const direction = params.get("direction") ?? "descending";

  if (!/^\d+$/.test(pageRaw) || !Number.isSafeInteger(page) || page < 1 || page > 100_000) {
    return NextResponse.json({ error: "Page must be a positive integer." }, { status: 400 });
  }
  if (!/^\d+$/.test(sizeRaw) || !Number.isSafeInteger(requestedSize) || ![10, 25, 50].includes(requestedSize)) {
    return NextResponse.json({ error: "pageSize must be one of 10, 25 or 50." }, { status: 400 });
  }
  if (query.length > 100) return NextResponse.json({ error: "Search query is too long." }, { status: 400 });
  if (!sortKeys.includes(sortRaw as SortKey)) return NextResponse.json({ error: "Unsupported sort field." }, { status: 400 });
  if (direction !== "ascending" && direction !== "descending") return NextResponse.json({ error: "Unsupported sort direction." }, { status: 400 });
  if ([...params.keys()].some((key) => !["page", "pageSize", "q", "sort", "direction"].includes(key))) {
    return NextResponse.json({ error: "Unsupported query parameter." }, { status: 400 });
  }

  const needle = query.toLocaleLowerCase();
  const filtered = records.filter((record) => `${record.id} ${record.name} ${record.owner} ${record.status}`.toLocaleLowerCase().includes(needle));
  const sorted = [...filtered].sort((a, b) => {
    const result = String(a[sortRaw as SortKey]).localeCompare(String(b[sortRaw as SortKey]));
    return direction === "ascending" ? result : -result;
  });
  const pageCount = Math.max(1, Math.ceil(sorted.length / requestedSize));
  const safePage = Math.min(page, pageCount);
  const start = (safePage - 1) * requestedSize;
  return NextResponse.json({
    data: sorted.slice(start, start + requestedSize),
    page: safePage,
    pageSize: requestedSize,
    totalRowCount: sorted.length,
    pageCount,
  }, { headers: { "Cache-Control": "no-store" } });
}
