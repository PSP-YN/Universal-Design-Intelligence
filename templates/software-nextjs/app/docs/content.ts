export type GuideSection = { title: string; body: string; bullets?: string[]; code?: string };
export type Guide = { slug: string; title: string; category: string; summary: string; readingTime: string; sections: GuideSection[] };

export const guides: Guide[] = [
  {
    slug: "getting-started", title: "Getting started with UDI", category: "Start here", summary: "Set up the local design-intelligence workflow, keep your source library private and generate your first task-specific context pack.", readingTime: "6 min",
    sections: [
      { title: "What UDI does", body: "UDI is a research-backed workflow and toolkit for product design, UI/UX, frontend implementation and verification. It helps structure design work and retrieve relevant principles. It does not replace product judgment, user research or engineering review." },
      { title: "Install the project", body: "Clone the repository and install the pinned workspace dependencies. Use the Node.js and pnpm versions declared by the repository, then build the React package before running the Next.js starter.", code: "git clone https://github.com/PSP-YN/Universal-Design-Intelligence.git\ncd Universal-Design-Intelligence\npnpm install --frozen-lockfile\npnpm --dir packages/react build\npnpm --dir templates/software-nextjs dev" },
      { title: "Keep private sources local", body: "The 24-book corpus, extracted text, SQLite FTS5 index, generated context packs and owner profile are private local assets. They are gitignored and should not be uploaded to a public repository or third-party AI tool without permission." },
      { title: "Generate task-specific context", body: "Use the UDI CLI to select a workflow and a concrete task. Review the generated context before handing it to an AI tool; the pack is evidence and direction, not an instruction to accept every recommendation.", code: "python3 scripts/udi_design.py design \"Design a responsive project analytics dashboard\" --output /tmp/udi-dashboard-brief.md\npython3 scripts/udi_design.py research \"keyboard interaction patterns for data tables\" --output /tmp/udi-table-research.md" },
      { title: "First project loop", body: "Start with a one-page brief, map the critical user journey, identify risky states, create the smallest prototype, then validate it against explicit acceptance criteria. Keep assumptions visible until real evidence replaces them." }
    ]
  },
  {
    slug: "design-workflow", title: "The product design workflow", category: "Product design", summary: "A repeatable path from problem framing and user research to interaction design, visual systems, implementation and release review.", readingTime: "8 min",
    sections: [
      { title: "1. Frame the problem", body: "Define the target user, context, trigger, current workaround, desired outcome and measurable success condition. Separate user evidence from stakeholder assumptions.", bullets: ["Write the problem without prescribing a feature", "Identify primary and secondary tasks", "Record constraints, risks and unknowns", "Define a measurable outcome and guardrails"] },
      { title: "2. Research and model the journey", body: "Use interviews, contextual inquiry, observation and task-based usability testing when the decision requires them. Map user actions, expectations, decisions, breakdowns and recovery paths. Do not treat a persona or journey map as evidence unless it is grounded in research." },
      { title: "3. Design information and interaction", body: "Define information architecture, navigation, content hierarchy, task flows and state transitions before polishing visuals. Include loading, empty, error, offline, permission, validation and undo/recovery states." },
      { title: "4. Establish visual rules", body: "Use typography, spacing, color, grid, density, hierarchy and motion to support the task. Prefer semantic design tokens and reusable components. Check contrast and responsive reflow rather than relying on visual taste alone." },
      { title: "5. Prototype and test", body: "Choose fidelity based on the uncertainty being tested. Test representative tasks with realistic content and constraints. Record completion, errors, time, confidence and qualitative feedback; distinguish observation from interpretation." },
      { title: "6. Implement and verify", body: "Build semantic HTML, keyboard-operable controls, responsive layouts and explicit state handling. Verify with automated tests, accessibility checks, browser coverage, performance profiling and manual assistive-technology review." }
    ]
  },
  {
    slug: "research-library", title: "Research library and evidence", category: "Research", summary: "Understand the private 24-book corpus, source locators, topic routing, retrieval boundaries and how to cite research accurately.", readingTime: "5 min",
    sections: [
      { title: "Corpus scope", body: "The private library contains 24 books: 19 PDFs and 5 EPUBs. Extracted content is indexed locally with SQLite FTS5. The current public notes provide selected domain and chapter syntheses, not exhaustive chapter-by-chapter summaries." },
      { title: "Locators and evidence", body: "PDF citations use extracted physical page indices, which may differ from printed page numbers. EPUB citations use spine sections and human-readable headings. Confirm the source passage before treating a synthesis as a direct quotation or universal rule." },
      { title: "Topic-aware retrieval", body: "UDI routes tasks to relevant notes across UX research, interaction design, visual craft, accessibility, content, frontend engineering and architecture. Explicit technical topics are prioritized so generic interface vocabulary does not crowd out specialist sources." },
      { title: "Use evidence responsibly", body: "Record the source, locator, claim, context and limits. Cross-check time-sensitive technical recommendations against current primary documentation. Do not infer an edition when local file metadata is incomplete." },
      { title: "Private data boundary", body: "Never commit source PDFs/EPUBs, extracted text, local index databases, generated private packs or personal design profile files. Inspect `git status` and `.gitignore` before publishing." }
    ]
  },
  {
    slug: "react-library", title: "React component library", category: "Implementation", summary: "Install and use the UDI React package, its accessible primitives, DataTable, forms, query client and design tokens.", readingTime: "7 min",
    sections: [
      { title: "Package overview", body: "`@udi/react` is a typed React 19 package with reusable interface primitives, forms, navigation, data display, query utilities and CSS token exports. The current package is version 0.1.0; treat APIs as an actively evolving foundation." },
      { title: "Import components and styles", body: "Install the package in a React application, then import the component and its token/component styles. Keep client components for interactive primitives and callbacks.", code: "import { Button, DataTable, TextField } from \"@udi/react\";\nimport \"@udi/react/tokens.css\";\nimport \"@udi/react/styles.css\";" },
      { title: "DataTable behavior", body: "DataTable uses a native HTML table rather than an ARIA grid. It supports sorting, global search, per-column text filters, pagination, controlled server modes and row selection. For server-wide bulk actions, keep selected keys in the parent and pass `getSelectedRows(keys)` to resolve records across pages." },
      { title: "Forms and asynchronous data", body: "The form hook supports typed values, synchronous/asynchronous validation, field state and submit lifecycle. QueryClient provides bounded in-memory caching, deduplication, retries, AbortSignal cancellation and invalidation. It is intentionally smaller than a full data-fetching framework." },
      { title: "Application responsibilities", body: "Authentication, authorization, tenant isolation, persistence, backend validation, rate limiting and production observability remain application responsibilities. The starter API is a static local demonstration, not a production backend." }
    ]
  },
  {
    slug: "tokens-figma", title: "Design tokens and Figma workflow", category: "Design systems", summary: "Export semantic tokens to DTCG format, review imports safely and understand what still requires a real Figma round-trip.", readingTime: "5 min",
    sections: [
      { title: "Canonical source", body: "`packages/tokens/tokens.json` is the canonical UDI token source. Generated DTCG exports live under `packages/tokens/figma-export/`. Do not edit generated files as the source of truth." },
      { title: "Export and verify", body: "The exporter creates core, theme and density sets using DTCG 2025.10 value shapes. The check command validates deterministic exports and the committed manifest.", code: "python3 scripts/figma_tokens.py export\npython3 scripts/figma_tokens.py check" },
      { title: "Review an import", body: "The review command compares an external DTCG or Tokens Studio export against a selected set. It reports changed, added, missing and type-mismatched tokens and hashes both inputs. It is read-only and never applies changes to canonical JSON or CSS.", code: "python3 scripts/figma_tokens.py review --input /path/to/figma-export.json --set core --output /tmp/figma-review.md" },
      { title: "Live integration status", body: "The exporter and import-review foundation are implemented. A live Figma file, plugin round-trip, variable mapping and a reviewed change applied to canonical tokens have not yet been validated. Do not describe the repository as having a completed live Figma integration." }
    ]
  },
  {
    slug: "quality-benchmarks", title: "Quality gates and AI benchmarks", category: "Verification", summary: "Run the automated checks, interpret browser and accessibility results, and compare AI-assisted work without biased claims.", readingTime: "7 min",
    sections: [
      { title: "Local quality gates", body: "Run Python unit tests, contrast checks, token export validation, React package tests, TypeScript checks, lint, browser tests and the optimized production build before a release.", code: "python3 -m unittest discover -s scripts/tests -v\npython3 scripts/validate_design_tokens.py\npython3 scripts/figma_tokens.py check\npython3 scripts/udi_seo_audit.py templates/software-nextjs/.next/server/app\npython3 scripts/validate_caption_layout.py templates/video/examples/vertical-caption-layout.json --preset vertical-9x16\npnpm --dir packages/react test\npnpm --dir templates/software-nextjs typecheck\npnpm --dir templates/software-nextjs lint\npnpm --dir templates/software-nextjs build" },
      { title: "Browser coverage", body: "Playwright runs Chromium, Firefox and WebKit with route, interaction, responsive, axe and visual-regression coverage. The current suite has 72 tests per engine. Screenshot baselines must be reviewed when intentionally changed." },
      { title: "Accessibility boundaries", body: "Automated axe and contrast checks catch a subset of issues. They do not certify WCAG conformance. Manual keyboard-only, screen-reader, zoom/reflow, touch-target and physical-device testing remains necessary." },
      { title: "Fair AI comparisons", body: "Use identical prompts, project snapshots, acceptance tests and environments for baseline and UDI-assisted trials. Run multiple trials, preserve context fingerprints, score with evidence and have a human review results. Do not claim one AI tool is better from a single unpaired run." },
      { title: "Release discipline", body: "Review diffs, keep private assets out of Git, check CI, document known limitations and retain a rollback path. A successful build is not proof of user value, security or accessibility." }
    ]
  },
  {
    slug: "secure-integrations", title: "Secure application integrations", category: "Implementation", summary: "Extend the starter with server-verified identity, tenant-scoped authorization, safe mutations, protected caching and security tests.", readingTime: "9 min",
    sections: [
      { title: "Know the demo boundary", body: "The starter projects API is a fixed in-memory fixture. It validates query parameters but does not authenticate callers, authorize records, isolate tenants, persist data or rate-limit requests. Do not connect customer data until these controls exist." },
      { title: "Use a server-only identity adapter", body: "Verify sessions/tokens with the selected identity provider's server SDK. Derive user, tenant and role claims from that verified identity, never from form data, query parameters, local storage or React props. Keep privileged keys server-only and outside NEXT_PUBLIC variables." },
      { title: "Authorize every resource operation", body: "Treat every Route Handler and Server Action as a public entry point. Deny by default, check the exact action and resource on the server, and scope database reads/writes by the verified tenant in the query itself. Hiding a button is not authorization; changing an object ID must not expose another tenant's data." },
      { title: "Validate and mutate safely", body: "Client validation improves feedback; server validation is authoritative. Enforce size, type, enum, range and unknown-key rules; use parameterized queries and database constraints. Re-fetch and authorize the target within sensitive write flows, and make retries safe for non-idempotent actions." },
      { title: "Protect cache and operational boundaries", body: "Do not share user-specific cached responses across identities or tenants. Clear client query caches on sign-out and account/tenant switch. Apply rate limits, body limits, pagination ceilings and timeouts at a trusted server/edge boundary. Keep secrets and raw personal content out of logs." },
      { title: "Test denied paths, not just success", body: "Test missing/expired sessions, insufficient permissions, cross-tenant ID substitution, invalid payloads, cache isolation, rate limits, duplicate submissions and safe error responses. Assert persisted state as well as HTTP/action results. See docs/SECURE-INTEGRATION-PATTERNS.md for the complete security matrix and production gate." },
      { title: "Production boundary", body: "A successful build, browser suite or axe scan does not establish authentication, authorization, tenant isolation or production security. The provider, database, deployment, privacy policy and incident response must be selected and reviewed for each consuming application." }
    ]
  },
  {
    slug: "growth-measurement", title: "Product growth and measurement", category: "Growth", summary: "Define event taxonomies, meaningful funnels, privacy-aware analytics, controlled experiments and search/AI referral measurement.", readingTime: "8 min",
    sections: [
      { title: "Measure user outcomes", body: "Choose metrics that inform a product decision. Define the population, event, denominator, time window, owner, source and limitations before building a dashboard." },
      { title: "Instrument a small event taxonomy", body: "Use stable verb-based events such as account_created, onboarding_step_completed, primary_task_started and primary_task_completed. Collect only the properties needed for a defined analysis. Avoid direct identifiers, raw user content, secrets and sensitive attributes." },
      { title: "Build a task funnel", body: "Track eligible users, entry, critical progress, verified success and repeat value. Report drop-off and guardrails at each stage. Make the denominator and cohort window explicit." },
      { title: "Design valid experiments", body: "Specify hypothesis, target population, randomization unit, primary metric, guardrails, minimum detectable effect, sample-size method, duration and stopping rules before launch. Watch for sample-ratio mismatch, novelty and interference." },
      { title: "Measure search and AI referrals", body: "Separate search impressions/clicks, known AI referrals, direct/unknown traffic and qualified task completion. Referrers may be stripped, so missing attribution is not proof that an AI assistant was not involved. Review AI citations qualitatively and do not infer universal ranking." },
      { title: "Templates and playbooks", body: "Use `templates/analytics/event-taxonomy.csv`, `templates/experiments/experiment-brief.md`, `docs/GROWTH-MEASUREMENT.md` and `docs/AI-SEARCH-REFERRAL-MEASUREMENT.md`. Apply the SEO/AEO/GEO quality playbook without promising rankings or citations." }
    ]
  },
  {
    slug: "video-production", title: "Video and short-form production", category: "Creative workflow", summary: "Plan scripts and storyboards, validate caption layout, export with FFmpeg and review audio, visuals, accessibility and publishing readiness.", readingTime: "7 min",
    sections: [
      { title: "Brief before editing", body: "Define the viewer, objective, promise, one core message, duration, aspect ratio, language, CTA, claims to verify and asset rights. Use `templates/video/VIDEO-BRIEF.md`." },
      { title: "Script and storyboard", body: "Break the story into timecoded beats. For each beat record viewer purpose, visual, narration, on-screen text, sound, transition and source/rights. Use `templates/video/VIDEO-SCRIPT-AND-STORYBOARD.md`." },
      { title: "Caption and safe-zone review", body: "Captions must be accurate, synchronized, readable and separated from important interface controls. Run `python3 scripts/validate_caption_layout.py templates/video/examples/vertical-caption-layout.json --preset vertical-9x16`. Presets are conservative editable design heuristics, not official platform UI guarantees." },
      { title: "Reusable motion graphics", body: "The optional Remotion project at `templates/video/remotion-starter` includes animated titles, lower thirds, quote cards and metric reveals, plus vertical and landscape compositions. Install and preview it independently with `pnpm install` and `pnpm dev`; render with the documented commands. Replace sample claims and metrics, and review the separate Remotion Free License eligibility before organizational use." },
      { title: "Export derivatives", body: "Keep a high-quality master and export vertical, square or landscape derivatives using the FFmpeg starting points in `templates/video/VIDEO-EXPORT-PRESETS.md`. Check the actual file with ffprobe and play it on another device." },
      { title: "Quality and publishing", body: "Review speech intelligibility, music rights, loudness, contrast, caption timing, flashing, safe zones, crop, frame rate, black frames and audio sync. Use `templates/video/VIDEO-QUALITY-AND-PUBLISHING-CHECKLIST.md` and recheck current platform requirements on publish day." },
      { title: "Limits", body: "The validator checks normalized caption boxes, text length, line count and foreground/background contrast. It does not inspect video pixels, detect UI overlays automatically, validate a platform upload or replace human editorial review." }
    ]
  }
];
