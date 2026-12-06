import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { guides } from "../content";
import "../docs.css";

type Props = { params: Promise<{ slug: string }> };
export function generateStaticParams() { return guides.map((guide) => ({ slug: guide.slug })); }
export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { slug } = await params;
  const guide = guides.find((item) => item.slug === slug);
  if (!guide) return { title: "Guide not found" };
  return { title: guide.title, description: guide.summary, alternates: { canonical: `/docs/${guide.slug}` }, openGraph: { title: `${guide.title} | UDI`, description: guide.summary, type: "article" } };
}

export default async function DocsGuidePage({ params }: Props) {
  const { slug } = await params;
  const guide = guides.find((item) => item.slug === slug);
  if (!guide) notFound();
  const currentIndex = guides.findIndex((item) => item.slug === slug);
  const previous = guides[currentIndex - 1];
  const next = guides[currentIndex + 1];
  return <main className="docs-page">
    <a className="udi-skip-link" href="#guide-main">Skip to content</a>
    <header className="site-header"><div className="udi-container header-inner">
      <Link className="wordmark" href="/">UDI<span>.</span></Link>
      <nav aria-label="Main navigation" className="site-nav"><Link href="/">Home</Link><Link href="/docs" aria-current="page">Docs</Link><Link href="/components">Components</Link><Link href="/resources">Resources</Link></nav>
      <Link className="resource-header-cta" href="/docs">All guides</Link>
    </div></header>
    <div className="docs-guide-layout udi-container" id="guide-main">
      <aside className="docs-sidebar" aria-label="Documentation guides"><Link href="/docs" className="docs-sidebar-home">← All documentation</Link><p className="docs-sidebar-label">GUIDES</p><nav aria-label="Guide navigation">{guides.map((item) => <Link key={item.slug} href={`/docs/${item.slug}`} aria-current={item.slug === slug ? "page" : undefined}>{item.title}</Link>)}</nav></aside>
      <article className="docs-article">
        <div className="docs-breadcrumb"><Link href="/docs">Documentation</Link><span aria-hidden="true">/</span><span>{guide.category}</span></div>
        <div className="docs-article-head"><p className="docs-eyebrow">{guide.category.toUpperCase()} / {guide.readingTime.toUpperCase()} READ</p><h1>{guide.title}</h1><p>{guide.summary}</p></div>
        <div className="docs-toc"><p>ON THIS PAGE</p><ul>{guide.sections.map((section, index) => <li key={section.title}><a href={`#section-${index + 1}`}>{section.title}</a></li>)}</ul></div>
        <div className="docs-prose">{guide.sections.map((section, index) => <section id={`section-${index + 1}`} key={section.title}><h2>{section.title}</h2><p>{section.body}</p>{section.bullets ? <ul>{section.bullets.map((bullet) => <li key={bullet}>{bullet}</li>)}</ul> : null}{section.code ? <pre><code>{section.code}</code></pre> : null}</section>)}</div>
        <nav className="docs-pager" aria-label="Guide pagination">{previous ? <Link href={`/docs/${previous.slug}`}><span>PREVIOUS</span><strong>← {previous.title}</strong></Link> : <span />}{next ? <Link href={`/docs/${next.slug}`}><span>NEXT</span><strong>{next.title} →</strong></Link> : <Link href="/docs"><span>FINISH</span><strong>All guides →</strong></Link>}</nav>
      </article>
    </div>
    <footer className="site-footer"><div className="udi-container footer-inner"><span>UDI / Universal Design Intelligence</span><span>Useful by design. Tested in practice.</span></div></footer>
  </main>;
}
