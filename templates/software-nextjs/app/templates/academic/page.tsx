import type { Metadata } from "next";
import Link from "next/link";

export const metadata: Metadata = {
  title: "Academic mini-project starter",
  description: "A practical, evidence-first framework for scoping, building, validating, documenting and presenting a university software mini-project.",
  alternates: { canonical: "/templates/academic" },
  openGraph: { title: "Academic mini-project starter", description: "Move from a scoped problem to a reproducible demo and defensible report.", type: "website" },
};

const deliverables = [
  ["01", "Project brief", "Define the user, problem, scope, requirements, constraints, risks and measurable acceptance criteria."],
  ["02", "Report outline", "Structure the literature review, methodology, design, implementation, testing, results and limitations."],
  ["03", "Validation and ethics", "Record reproducible tests, participant safeguards, privacy boundaries and research-integrity checks."],
  ["04", "Demo runbook", "Prepare setup, health checks, a short proof path, failure recovery and an offline fallback."],
  ["05", "Presentation and viva", "Explain the problem, prior work, architecture, implementation, evidence and honest limitations."],
  ["06", "Claim register", "Trace each important statement to its original source, date, method and verification state."],
];

const milestones = [
  ["Frame", "Approve the problem, users, scope and acceptance criteria before choosing a stack."],
  ["Prototype", "Build one end-to-end vertical slice with a real input and visible outcome."],
  ["Integrate", "Complete the must-have path, data flow, failure behavior and documentation."],
  ["Validate", "Run reproducible tests, record evidence and correct the highest-impact defects."],
  ["Present", "Prepare the report and rehearse the demo from a clean start with a fallback."],
];

export default function AcademicTemplatePage() {
  const sourceTemplates = "https://github.com/PSP-YN/Universal-Design-Intelligence/tree/main/templates/academic-mini-project";
  return <main className="resource-page">
    <a className="udi-skip-link" href="#academic-main">Skip to content</a>
    <header className="site-header"><div className="udi-container header-inner">
      <Link className="wordmark" href="/">UDI<span>.</span></Link>
      <nav aria-label="Main navigation" className="site-nav"><Link href="/">Home</Link><Link href="/docs">Docs</Link><Link href="/resources">Resources</Link><Link href="/templates/hackathon">Hackathon</Link></nav>
      <Link className="resource-header-cta" href={sourceTemplates}>Open templates ↗</Link>
    </div></header>
    <div id="academic-main">
      <section className="resource-hero"><div className="udi-container resource-hero-inner">
        <p className="resource-eyebrow">UDI / ACADEMIC PROJECT KIT</p>
        <h1>Build the project.<br/><em>Defend the evidence.</em></h1>
        <p>A practical framework for university software mini-projects: define a real problem, build a working slice, validate it and explain exactly what the evidence supports.</p>
        <div className="resource-hero-links"><a href="#deliverables">Explore the templates ↓</a><a href="#workflow">Project workflow ↓</a><a href="#integrity">Integrity and ethics ↓</a></div>
      </div></section>
      <section className="resource-section" id="deliverables"><div className="udi-container">
        <div className="resource-heading"><p className="resource-eyebrow">01 / PROJECT DELIVERABLES</p><h2>Everything needed to take a project from brief to review.</h2><p>Use the files as working documents. Replace placeholders and adapt the structure to your department&apos;s prescribed format and rubric.</p></div>
        <div className="resource-tool-grid">{deliverables.map(([number,title,detail])=><article className="resource-tool" key={number}><span className="resource-index">{number}</span><p className="resource-tool-role">PROJECT TEMPLATE</p><h3>{title}</h3><p>{detail}</p><a href={sourceTemplates}>Open source template ↗</a></article>)}</div>
      </div></section>
      <section className="resource-section resource-tint" id="workflow"><div className="udi-container">
        <div className="resource-heading"><p className="resource-eyebrow">02 / DELIVERY WORKFLOW</p><h2>Build a complete path before adding more features.</h2><p>Keep the scope achievable and the verification plan visible throughout the project.</p></div>
        <div className="resource-checklist">{milestones.map(([title,detail],index)=><article key={title}><span>0{index+1}</span><div><h3>{title}</h3><p>{detail}</p></div></article>)}</div>
      </div></section>
      <section className="resource-section" id="integrity"><div className="udi-container">
        <div className="resource-heading"><p className="resource-eyebrow">03 / ACADEMIC INTEGRITY</p><h2>Do not manufacture evidence.</h2><p>Report what was actually built, measured and reviewed. Separate implemented functionality from simulations, targets and future work.</p></div>
        <div className="resource-stack-grid">
          <article><h3>Research honestly</h3><p>Do not invent interviews, participants, surveys, statistics, approvals or test outcomes. Obtain required supervision and consent before participant research.</p></article>
          <article><h3>Protect data</h3><p>Minimize personal data, avoid committing credentials or private records, and document storage, access, retention and deletion.</p></article>
          <article><h3>Attribute sources</h3><p>Use original papers, standards and official documentation. Record dates, methods, scope and third-party code or asset licenses.</p></article>
        </div>
        <p className="resource-note">Follow your institution&apos;s rules for AI assistance, collaboration, citations and participant research. This starter does not replace supervisor approval or an institutional ethics review.</p>
      </div></section>
      <section className="resource-final"><div className="udi-container"><p className="resource-eyebrow">04 / START HERE</p><h2>Make the next review<br/>easy to verify.</h2><p>Open the project brief first. Agree on the user, problem and acceptance criteria before committing to a technology stack.</p><div><a href={sourceTemplates}>Open all academic templates ↗</a><Link href="/templates/hackathon">Open the hackathon project template ↗</Link><Link href="/docs/quality-benchmarks">Review UDI quality gates ↗</Link></div></div></section>
    </div>
    <footer className="site-footer"><div className="udi-container footer-inner"><span>UDI / Universal Design Intelligence</span><span>Evidence before claims. Working software before slides.</span></div></footer>
  </main>;
}
