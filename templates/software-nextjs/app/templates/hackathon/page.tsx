import type { Metadata } from "next";
import Link from "next/link";

export const metadata: Metadata = {
  title: "Hackathon project landing page template",
  description: "A responsive project page for explaining the problem, solution, live demo, architecture, impact and team.",
  alternates: { canonical: "/templates/hackathon" },
  openGraph: { title: "Hackathon project landing page template", description: "Explain the problem, demonstrate the product and make the project easy to evaluate.", type: "website" },
};

const pillars = [
  ["01", "Problem, not buzzwords", "Describe who experiences the problem, when it happens and what it costs them. Add evidence and cite its source."],
  ["02", "A demo that proves it", "Show the shortest working path from input to outcome. Label simulated, mocked and planned functionality honestly."],
  ["03", "A build judges can inspect", "Explain the architecture, data flow, constraints and what your team actually implemented during the event."],
];
const steps = [
  ["01", "Start with a real user", "Show the user, their context and the exact moment the problem occurs."],
  ["02", "Run the core workflow", "Use real inputs and show the system's response. Keep setup out of the critical path."],
  ["03", "Verify the outcome", "Show the result, its source and the next action. Include failure or fallback behavior."],
];

export default function HackathonTemplatePage() {
  return <main className="hackathon-page">
    <a className="udi-skip-link" href="#hackathon-main">Skip to content</a>
    <header className="hack-nav"><div className="hack-container hack-nav-inner">
      <Link className="hack-brand" href="/">UDI<span>/</span>FIELDNOTES</Link>
      <nav aria-label="Project sections" className="hack-nav-links"><a href="#problem">Problem</a><a href="#solution">Solution</a><a href="#demo">Demo</a><a href="#build">Build</a><a href="#team">Team</a></nav>
      <a className="hack-nav-cta" href="#demo">Explore the demo ↗</a>
    </div></header>
    <div id="hackathon-main">
      <section className="hack-hero"><div className="hack-container hack-hero-grid">
        <div className="hack-hero-copy"><p className="hack-kicker"><span /> HACKATHON PROJECT TEMPLATE</p><h1>Make the problem <em>impossible to ignore.</em></h1>
          <p className="hack-lede">A project page that gets from the real-world problem to a working demo without making judges search for the point.</p>
          <div className="hack-hero-actions"><a className="hack-button hack-button-primary" href="#demo">See the demo flow ↘</a><a className="hack-text-link" href="#build">How it is built</a></div>
          <p className="hack-honesty-note"><strong>Template note</strong> Replace sample copy, evidence, links and demo media. Do not present placeholders or simulated behavior as shipped functionality.</p>
        </div>
        <aside className="hack-hero-aside" aria-label="Project page structure"><div className="hack-index-head"><span>THE PROJECT BRIEF</span><span>01 — 06</span></div>
          {["Problem|Who needs this, and why?","Solution|What changes for them?","Live demo|Show the working path","Architecture|What did you actually build?","Impact|How will you measure it?","Team|Who made it happen?"].map((v,i)=><div className={i===2?"hack-index-item hack-index-active":"hack-index-item"} key={v}><span>0{i+1}</span><div><b>{v.split("|")[0]}</b><small>{v.split("|")[1]}</small></div><span className="hack-index-state">0{i+1}</span></div>)}
          <p className="hack-index-foot">A CLEAR STORY IS A PRODUCT FEATURE.</p>
        </aside>
      </div><div className="hack-hero-bottom"><div className="hack-container"><span>BUILT FOR THE ROOM</span><span>Judges · Mentors · Users · Future collaborators</span><span>SCROLL TO EXPLORE ↓</span></div></div></section>

      <section className="hack-section hack-problem" id="problem"><div className="hack-container hack-two-col">
        <div><p className="hack-section-label">01 / THE PROBLEM</p><h2>Start with the friction people already feel.</h2></div>
        <div className="hack-section-copy"><p className="hack-big-copy">[Describe the specific problem in one clear sentence. Avoid starting with your technology.]</p><p>Who is affected? In what setting? What do they do today, and where does that process fail? Use one credible statistic, interview finding or direct observation, with a source and date.</p>
          <div className="hack-evidence"><span className="hack-evidence-mark">↗</span><div><b>Evidence belongs here</b><small>[Source name · publication date · link to original evidence]</small></div><span className="hack-placeholder-tag">REPLACE</span></div>
        </div>
      </div></section>

      <section className="hack-section hack-solution" id="solution"><div className="hack-container">
        <div className="hack-section-heading"><p className="hack-section-label">02 / THE SOLUTION</p><h2>One useful outcome.<br/><em>One coherent workflow.</em></h2><p>Explain what your product changes for the user. Keep the value proposition specific and testable.</p></div>
        <div className="hack-capability-grid">{pillars.map(([n,t,b])=><article className="hack-capability" key={n}><span>{n}</span><h3>{t}</h3><p>{b}</p></article>)}</div>
      </div></section>

      <section className="hack-section hack-demo" id="demo"><div className="hack-container">
        <div className="hack-demo-heading"><div><p className="hack-section-label">03 / THE LIVE DEMO</p><h2>Show the work.<br/><em>Not just the slides.</em></h2></div><p>Keep the main path short. Make the demo resilient to slow networks, missing credentials and live-event surprises.</p></div>
        <div className="hack-demo-panel"><div className="hack-demo-top"><span><i/> DEMO RUNBOOK</span><span>REPLACE WITH YOUR LIVE PRODUCT</span></div>
          <div className="hack-demo-content"><div className="hack-demo-steps">{steps.map(([n,t,b])=><div className="hack-demo-step" key={n}><span>{n}</span><div><b>{t}</b><p>{b}</p></div></div>)}</div>
            <div className="hack-demo-placeholder"><div className="hack-play-mark">▶</div><b>Your product demo goes here</b><p>Embed a short, captioned walkthrough or link to the deployed application. Keep a local recording as a fallback.</p><span>NO DEMO MEDIA EMBEDDED IN THIS STARTER</span></div>
          </div><div className="hack-demo-footer"><span>DEMO CHECKLIST / 03 STEPS</span><span>Real inputs · Visible output · Honest limitations</span></div>
        </div>
      </div></section>

      <section className="hack-section hack-build" id="build"><div className="hack-container hack-build-grid">
        <div><p className="hack-section-label">04 / UNDER THE HOOD</p><h2>Make the engineering legible.</h2><p className="hack-build-intro">Show how the system works, where data comes from and which parts are real, simulated or still planned.</p><a className="hack-text-link" href="#team">Meet the people behind it ↘</a></div>
        <div className="hack-architecture">{[["01 / INPUT","User action or source data","[What enters the system?]"],["02 / CORE LOGIC","Your application and services","[What decisions or processing happen?]"],["03 / OUTPUT","Result the user can act on","[What is returned or changed?]"]].map(([n,t,b],i)=><div key={n}><div className={i===1?"hack-arch-node hack-arch-main":"hack-arch-node"}><span>{n}</span><b>{t}</b><small>{b}</small></div>{i!==2&&<div className="hack-arch-connector">↓ <small>{i===0?"VALIDATE / TRANSFORM":"VERIFY / RESPOND"}</small></div>}</div>)}<p className="hack-arch-caption">Replace this conceptual flow with your actual architecture. Identify external services and trust boundaries.</p></div>
      </div></section>

      <section className="hack-section hack-impact" id="impact"><div className="hack-container hack-impact-inner">
        <div><p className="hack-section-label">05 / IMPACT & VALIDATION</p><h2>Measure the outcome,<br/><em>not the applause.</em></h2><p>Choose a metric that proves the user is better off. State the baseline, target, measurement method and what evidence you have so far.</p></div>
        <div className="hack-metric-list">{["Primary user outcome","Reliability or quality measure","Adoption or task completion"].map((t,i)=><div key={t}><span>0{i+1}</span><b>[{t}]</b><small>{i===0?"Baseline: [known value] · Target: [measurable target]":i===1?"Method: [test, sample size and conditions]":"Evidence: [observed results, not projected claims]"}</small></div>)}<p className="hack-metric-disclaimer">If you have not measured a result yet, label it as a target or hypothesis.</p></div>
      </div></section>

      <section className="hack-section hack-team" id="team"><div className="hack-container hack-team-inner">
        <div><p className="hack-section-label">06 / THE TEAM</p><h2>Small team.<br/><em>Clear ownership.</em></h2><p>List contributors, roles and the work each person completed. Credit collaborators and open-source dependencies.</p></div>
        <div className="hack-team-card"><div className="hack-team-avatar">01</div><div><b>[Name · Role]</b><p>[Specific contribution and ownership]</p></div><span>REPLACE</span><div className="hack-team-divider"/><div className="hack-team-links"><a href="https://github.com/" target="_blank" rel="noreferrer">Source repository ↗</a><a href="https://www.linkedin.com/" target="_blank" rel="noreferrer">Team profile ↗</a></div></div>
      </div></section>

      <section className="hack-final-cta"><div className="hack-container hack-final-inner"><p className="hack-section-label">READY TO PRESENT?</p><h2>Give the next person<br/>a reason to believe.</h2><p>Replace these links with your deployed application, source repository and presentation deck.</p><div><a className="hack-button hack-button-light" href="#demo">View demo section ↗</a><a className="hack-final-link" href="#problem">Back to the problem ↑</a></div></div></section>
    </div>
    <footer className="hack-footer"><div className="hack-container"><span>UDI / FIELDNOTES</span><span>Clear claims. Working demos. Measurable outcomes.</span><Link href="/">Back to UDI starter ↗</Link></div></footer>
  </main>;
}
