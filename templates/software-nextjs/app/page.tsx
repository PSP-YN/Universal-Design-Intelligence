import Link from "next/link";
import { Button } from "@/components/button";

const principles = [
  { number: "01", title: "Clarity before decoration", text: "Information hierarchy, task flow and readable content come before visual effects." },
  { number: "02", title: "Accessible by default", text: "Semantic HTML, visible focus, keyboard access and reduced-motion support are baseline requirements." },
  { number: "03", title: "Measured performance", text: "Keep client JavaScript deliberate, optimize assets and validate real-user Core Web Vitals after launch." },
];

export default function HomePage() {
  return (
    <>
      <a className="udi-skip-link" href="#main">Skip to content</a>
      <header className="site-header">
        <div className="udi-container header-inner">
          <Link className="wordmark" href="/" aria-label="UDI Starter home">UDI<span>.</span></Link>
          <nav aria-label="Main navigation" className="site-nav">
            <Link href="#principles">Principles</Link>
            <Link href="#starter">Starter</Link>
            <Link href="/components">Components</Link>
            <Link href="/docs">Docs</Link>
            <Link href="/resources">Resources</Link>
            <Link href="/workspace">Workspace</Link>
            <Link href="/contact">Contact</Link>
          </nav>
          <Button href="#starter" variant="secondary">Explore the starter</Button>
        </div>
      </header>
      <main id="main">
        <section className="hero udi-container">
          <div className="hero-copy">
            <p className="eyebrow"><span aria-hidden="true" className="eyebrow-dot" /> SOFTWARE FOUNDATION / 01</p>
            <h1>Build useful software.<br /><em>Make every detail count.</em></h1>
            <p className="hero-description">A practical foundation for products people can understand, trust and use. Start with the user’s task, then earn the right to add complexity.</p>
            <div className="udi-cluster hero-actions">
              <Button href="#starter">Start building</Button>
              <Link className="text-link" href="#principles">Read the principles <span aria-hidden="true">↗</span></Link>
            </div>
            <p className="hero-note">Next.js App Router · TypeScript · UDI tokens · Playwright + axe</p>
          </div>
          <div className="hero-art" aria-label="Illustration of a structured product interface" role="img">
            <div className="art-top"><span /> <span /> <span /><small>PRODUCT / OVERVIEW</small></div>
            <div className="art-body">
              <div className="art-sidebar"><i /><i /><i /><i /></div>
              <div className="art-content"><b>Good work, made clear.</b><div className="art-chart"><span /><span /><span /><span /><span /><span /><span /></div><div className="art-cards"><i /><i /><i /></div></div>
            </div>
            <div className="art-caption">DESIGNED AROUND THE TASK</div>
          </div>
        </section>
        <section className="principles-section" id="principles">
          <div className="udi-container">
            <div className="section-heading"><p className="eyebrow">THE STANDARD</p><h2>Three rules. No shortcuts.</h2><p>Every screen should reduce uncertainty and help someone make progress.</p></div>
            <div className="udi-grid principle-grid">
              {principles.map((item) => <article className="udi-card principle-card" key={item.number}><span className="principle-number">{item.number}</span><h3>{item.title}</h3><p>{item.text}</p></article>)}
            </div>
          </div>
        </section>
        <section className="starter-section" id="starter">
          <div className="udi-container starter-inner">
            <div><p className="eyebrow">READY FOR YOUR PRODUCT</p><h2>Start with a real task.</h2><p>Replace this example with your product promise, primary user, and the single action that matters most.</p></div>
            <div className="starter-panel"><span className="udi-badge udi-badge--success">Foundation ready</span><h3>Build the first useful flow</h3><p>Use the brief in this template to define the problem before adding features.</p><Link className="udi-button udi-button--primary" href="/contact">Contact the team</Link></div>
          </div>
        </section>
      </main>
      <footer className="site-footer"><div className="udi-container footer-inner"><span>UDI / Universal Design Intelligence</span><span>Useful by design. Tested in practice.</span></div></footer>
    </>
  );
}
