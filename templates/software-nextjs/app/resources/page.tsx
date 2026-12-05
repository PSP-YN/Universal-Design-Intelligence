import type { Metadata } from "next";
import Link from "next/link";

export const metadata: Metadata = {
  title: "Design and build resources",
  description: "A practical directory of AI design and coding tools, web standards, accessibility, testing and product delivery resources.",
  alternates: { canonical: "/resources" },
  openGraph: { title: "UDI design and build resources", description: "Choose the right tool for each stage of product design and engineering.", type: "website" },
};

const aiTools = [
  { name: "ChatGPT", role: "Product thinking and review", detail: "Problem framing, research synthesis, architecture options, UX critique, copy and code explanations. Use a coding workflow when repository edits are required.", url: "https://chatgpt.com/" },
  { name: "OpenAI Codex", role: "Repository-level implementation", detail: "Agentic coding: inspect a repository, edit files, run commands and test changes. Review diffs and permissions.", url: "https://github.com/openai/codex" },
  { name: "Claude Code", role: "Terminal coding agent", detail: "Multi-file features, debugging, refactoring, tests and Git workflows. Keep approval boundaries and inspect changes.", url: "https://code.claude.com/docs/en/overview" },
  { name: "Cursor", role: "AI-assisted IDE", detail: "Codebase navigation, inline edits and agent tasks inside an existing project. Keep repository rules and test after edits.", url: "https://cursor.com/guides" },
  { name: "Gemini CLI", role: "Open-source terminal agent", detail: "Terminal-based agent for coding, project context and tool extensions. Check current quotas and model support.", url: "https://github.com/google-gemini/gemini-cli" },
  { name: "Figma AI / Make", role: "Design exploration and prototypes", detail: "Explore layouts and interactive prototypes from prompts or existing design files. Validate exported code before production.", url: "https://help.figma.com/hc/en-us/articles/23870272542231-Get-started-with-Figma-AI" },
  { name: "v0", role: "React and Next.js UI prototyping", detail: "Explore interfaces from prompts, mockups or repositories. Review architecture, data handling and accessibility.", url: "https://v0.dev/docs" },
  { name: "Penpot", role: "Open-source design platform", detail: "Design files, components, prototypes and design-system ownership. It is a design tool, not an AI coding agent.", url: "https://penpot.app/" },
];

const groups = [
  { title: "Standards and UX", items: [["W3C WAI", "Accessibility standards, tutorials and evaluation guidance.", "https://www.w3.org/WAI/"], ["WCAG 2.2", "Accessibility success criteria and conformance levels.", "https://www.w3.org/WAI/standards-guidelines/wcag/"], ["ARIA APG", "Patterns for menus, dialogs, tabs and widgets.", "https://www.w3.org/WAI/ARIA/apg/"], ["MDN Web Docs", "HTML, CSS, JavaScript and browser APIs.", "https://developer.mozilla.org/"], ["web.dev", "Performance and modern web guidance.", "https://web.dev/"]] },
  { title: "Design and component systems", items: [["Figma Learn", "Design workflows, prototyping and design systems.", "https://help.figma.com/"], ["Penpot", "Open-source design and prototyping.", "https://penpot.app/"], ["Storybook", "Build, test and document UI components in isolation.", "https://storybook.js.org/docs"], ["Material Design 3", "Interaction and component guidance.", "https://m3.material.io/"], ["Apple Human Interface Guidelines", "Platform-specific interaction and visual guidance.", "https://developer.apple.com/design/human-interface-guidelines/"]] },
  { title: "Testing, performance and security", items: [["Playwright", "Browser automation and end-to-end testing.", "https://playwright.dev/docs/intro"], ["axe-core", "Automated accessibility checks.", "https://github.com/dequelabs/axe-core"], ["Lighthouse", "Lab diagnostics for performance and accessibility.", "https://developer.chrome.com/docs/lighthouse/overview/"], ["OWASP ASVS", "Application security verification requirements.", "https://owasp.org/www-project-application-security-verification-standard/"], ["Google Search Central", "Crawlability, indexing and structured data.", "https://developers.google.com/search/docs"]] },
];

const elements = [
  ["Product clarity", "Audience, problem, value proposition, primary task and measurable outcome."],
  ["Landing page", "Specific headline, useful subheading, real CTA, product evidence, workflow, features, limitations, FAQ and contact."],
  ["Trust", "Real sources, genuine testimonials only, privacy information, ownership, support and transparent data practices."],
  ["Application shell", "Skip link, semantic landmarks, predictable navigation, page titles, account context and responsive layout."],
  ["Working states", "Loading, empty, success, error, offline, permission-denied, disabled, validation and recovery states."],
  ["Discoverability", "Unique metadata, canonical URLs, descriptive links, sitemap, robots rules and accurate structured data."],
  ["Release readiness", "Responsive testing, keyboard and screen-reader checks, performance budgets, security review, CI and rollback."],
];

export default function ResourcesPage() {
  return <main className="resource-page">
    <a className="udi-skip-link" href="#resources-main">Skip to content</a>
    <header className="site-header"><div className="udi-container header-inner">
      <Link className="wordmark" href="/">UDI<span>.</span></Link>
      <nav aria-label="Main navigation" className="site-nav"><Link href="/">Home</Link><Link href="/components">Components</Link><Link href="/workspace">Workspace</Link><Link href="/templates/hackathon">Hackathon template</Link><Link href="/templates/public-service">Public service template</Link></nav>
      <Link className="resource-header-cta" href="/contact">Get started</Link>
    </div></header>
    <div id="resources-main">
      <section className="resource-hero"><div className="udi-container resource-hero-inner">
        <p className="resource-eyebrow">UDI / FIELD GUIDE</p><h1>Choose the right tools.<br/><em>Ship the useful thing.</em></h1>
        <p>A practical directory for product design, AI-assisted development, web standards and verification. Tools accelerate work; evidence and testing determine whether the result is ready.</p>
        <div className="resource-hero-links"><a href="#ai-tools">Compare AI tools ↓</a><a href="#website-checklist">Website elements ↓</a><a href="#learning-resources">Standards and resources ↓</a></div>
      </div></section>
      <section className="resource-section" id="ai-tools"><div className="udi-container">
        <div className="resource-heading"><p className="resource-eyebrow">01 / AI TOOLBOX</p><h2>Use each AI for the job it does best.</h2><p>Do not force one model to handle research, design, coding, security and quality assurance without specialist checks.</p></div>
        <div className="resource-tool-grid">{aiTools.map((tool,index)=><article className="resource-tool" key={tool.name}><span className="resource-index">0{index+1}</span><p className="resource-tool-role">{tool.role}</p><h3>{tool.name}</h3><p>{tool.detail}</p><a href={tool.url} target="_blank" rel="noreferrer">Official site and docs ↗</a></article>)}</div>
        <p className="resource-note">Pricing, free tiers, quotas and features change. Check official terms before choosing a paid plan or uploading private material. AI-generated code is not production-ready until reviewed and tested.</p>
      </div></section>
      <section className="resource-section resource-tint" id="website-checklist"><div className="udi-container">
        <div className="resource-heading"><p className="resource-eyebrow">02 / WEBSITE ANATOMY</p><h2>What a useful website needs.</h2><p>Choose elements based on the user journey. A portfolio, public-service portal and SaaS dashboard should not share the same page structure by default.</p></div>
        <div className="resource-checklist">{elements.map(([title,detail],index)=><article key={title}><span>0{index+1}</span><div><h3>{title}</h3><p>{detail}</p></div></article>)}</div>
      </div></section>
      <section className="resource-section" id="tool-stack"><div className="udi-container">
        <div className="resource-heading"><p className="resource-eyebrow">03 / PRACTICAL STACK</p><h2>A lean toolkit that covers the full loop.</h2><p>Start with tools you already have. Add specialist software only when it solves a real bottleneck.</p></div>
        <div className="resource-stack-grid">{[["Design","Figma or Penpot for flows, visual systems and prototypes."],["Build","Existing IDE, Git, framework and UDI reusable components."],["AI assistance","One primary coding agent plus a separate reviewer for important changes."],["Verify","Playwright, axe-core, Lighthouse, keyboard testing and real-device review."],["Ship","GitHub, CI, preview deployments, environment secrets and rollback plan."],["Learn","User interviews, task completion data, support feedback and iteration notes."]].map(([title,detail])=><article key={title}><h3>{title}</h3><p>{detail}</p></article>)}</div>
      </div></section>
      <section className="resource-section resource-dark" id="learning-resources"><div className="udi-container">
        <div className="resource-heading"><p className="resource-eyebrow">04 / REFERENCE LIBRARY</p><h2>Use primary sources before opinions.</h2><p>Start with standards and official product documentation. Community examples are useful, but verify their age, assumptions and context.</p></div>
        <div className="resource-link-groups">{groups.map(group=><section key={group.title}><h3>{group.title}</h3><ul>{group.items.map(([name,detail,url])=><li key={name}><a href={url} target="_blank" rel="noreferrer">{name} ↗</a><p>{detail}</p></li>)}</ul></section>)}</div>
      </div></section>
      <section className="resource-final"><div className="udi-container"><p className="resource-eyebrow">05 / PUT IT INTO PRACTICE</p><h2>Start with a brief.<br/>Finish with evidence.</h2><p>Use the UDI project brief, agent instructions and quality gates in your repository. Build one complete workflow before expanding the feature list.</p><div><Link href="/contact">Open the project brief flow ↗</Link><Link href="/components">Explore reusable components ↗</Link><Link href="/templates/hackathon">Use the hackathon template ↗</Link><Link href="/templates/public-service">Explore the public-service template ↗</Link></div></div></section>
    </div>
    <footer className="site-footer"><div className="udi-container footer-inner"><span>UDI / Universal Design Intelligence</span><span>Useful by design. Tested in practice.</span></div></footer>
  </main>;
}
