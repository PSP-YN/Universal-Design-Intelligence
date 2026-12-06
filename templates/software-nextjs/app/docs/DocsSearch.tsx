"use client";
import { useMemo, useState } from "react";
import Link from "next/link";
import type { Guide } from "./content";

export function DocsSearch({ guides }: { guides: Guide[] }) {
  const [query, setQuery] = useState("");
  const results = useMemo(() => {
    const normalized = query.trim().toLocaleLowerCase();
    if (!normalized) return guides;
    return guides.filter((guide) => `${guide.title} ${guide.category} ${guide.summary} ${guide.sections.map((section) => `${section.title} ${section.body} ${(section.bullets ?? []).join(" ")}`).join(" ")}`.toLocaleLowerCase().includes(normalized));
  }, [guides, query]);
  return <div className="docs-search-block">
    <label className="docs-search-label" htmlFor="docs-search">Search documentation</label>
    <input id="docs-search" className="udi-input docs-search-input" type="search" value={query} onChange={(event) => setQuery(event.target.value)} placeholder="Search setup, research, components, tokens…" />
    <p className="docs-search-count" aria-live="polite">{results.length} {results.length === 1 ? "guide" : "guides"} {query.trim() ? "found" : "available"}</p>
    <div className="docs-card-grid">
      {results.map((guide) => <article className="docs-card" key={guide.slug}>
        <div className="docs-card-meta"><span>{guide.category}</span><span>{guide.readingTime}</span></div>
        <h2><Link href={`/docs/${guide.slug}`}>{guide.title}</Link></h2>
        <p>{guide.summary}</p>
        <Link className="docs-card-link" href={`/docs/${guide.slug}`}>Read guide <span aria-hidden="true">→</span></Link>
      </article>)}
      {results.length === 0 ? <div className="docs-empty"><h2>No matching guides</h2><p>Try a broader term such as “design”, “React” or “accessibility”.</p><button className="docs-reset" type="button" onClick={() => setQuery("")}>Clear search</button></div> : null}
    </div>
  </div>;
}
