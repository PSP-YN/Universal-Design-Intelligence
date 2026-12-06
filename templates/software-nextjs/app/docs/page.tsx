import type { Metadata } from "next";
import Link from "next/link";
import { DocsSearch } from "./DocsSearch";
import { guides } from "./content";
import "./docs.css";

export const metadata: Metadata = {
  title: "Documentation",
  description: "Guides for setting up Universal Design Intelligence, researching product UX, using the React library, managing design tokens and validating quality.",
  alternates: { canonical: "/docs" },
  openGraph: { title: "UDI documentation", description: "Build thoughtful software with a research-backed design and engineering workflow.", type: "website" },
};

export default function DocsIndexPage() {
  return <main className="docs-page">
    <a className="udi-skip-link" href="#docs-main">Skip to content</a>
    <header className="site-header"><div className="udi-container header-inner">
      <Link className="wordmark" href="/">UDI<span>.</span></Link>
      <nav aria-label="Main navigation" className="site-nav"><Link href="/">Home</Link><Link href="/docs" aria-current="page">Docs</Link><Link href="/components">Components</Link><Link href="/resources">Resources</Link><Link href="/workspace">Workspace</Link></nav>
      <Link className="resource-header-cta" href="/contact">Get started</Link>
    </div></header>
    <div id="docs-main">
      <section className="docs-hero"><div className="udi-container">
        <p className="docs-eyebrow">UDI / DOCUMENTATION</p><h1>Build with a clear<br/><em>design rationale.</em></h1>
        <p>Guides for the UDI workflow, private research library, reusable React components, design tokens and quality gates. Start with setup, then use the guide that matches your task.</p>
        <div className="docs-hero-meta"><span>8 practical guides</span><span>Research-led, implementation-ready</span><span>Open source toolkit</span></div>
      </div></section>
      <section className="docs-content udi-container">
        <div className="docs-intro"><div><p className="docs-eyebrow">START HERE</p><h2>Find the right guide.</h2><p>Search by task or browse by stage. Each guide includes concrete steps, code examples and explicit limitations.</p></div><Link href="/docs/getting-started" className="docs-primary-link">Read the setup guide <span aria-hidden="true">→</span></Link></div>
        <DocsSearch guides={guides} />
      </section>
    </div>
    <footer className="site-footer"><div className="udi-container footer-inner"><span>UDI / Universal Design Intelligence</span><span>Useful by design. Tested in practice.</span></div></footer>
  </main>;
}
