# Living Research Sources

**Research review date:** 2026-12-06 (expanded official-source review across accessibility, frontend tooling, video policy, Schema.org and Indian data-protection commencement; see dated review notes below). Recheck official documentation before each major release; standards and platform policies change.

## Accessibility
- WCAG 2.2 Recommendation: https://www.w3.org/TR/WCAG22/
- W3C WCAG overview and version history: https://www.w3.org/WAI/standards-guidelines/wcag/
- WCAG 2.2 covers web content across desktop, mobile and other devices; its criteria are testable and conformance requires a combination of automated testing and human evaluation.
- Default engineering target: WCAG 2.2 AA, subject to product, jurisdiction and contractual requirements. AA is a target, not a certification claim.

## Search and content discovery
- Google Search Essentials: https://developers.google.com/search/docs/essentials
- Google SEO Starter Guide: https://developers.google.com/search/docs/fundamentals/seo-starter-guide
- Google Search documentation: https://developers.google.com/search/docs
- Google generative AI search guidance: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- Google AI-generated content guidance: https://developers.google.com/search/docs/fundamentals/using-gen-ai-content
- Schema.org: https://schema.org/docs/documents.html
- Google Search Console: https://search.google.com/search-console/about

### Current Google-specific implications
- Google's own AI search guidance says to continue foundational SEO, create unique and helpful people-first content, and avoid chasing GEO/AEO hacks. It specifically cautions against unnecessary AI text files and artificial content chunking as ranking tricks.
- Google states that scaled AI-generated pages without added user value may violate its scaled content abuse policy. AI-assisted content must be fact-checked and reviewed, including metadata, structured data and image alternatives.
- Technical SEO makes pages eligible to be understood and considered; it does not guarantee indexing, ranking or AI citations.
- Do not treat AEO/GEO as guaranteed independent ranking systems. Optimize clarity, provenance, crawlability and original value; measure actual outcomes where possible.
- Google Search Central's documentation update log records a 2026-12-02 consolidation of AI-features guidance into the AI optimization guide, including guidance on generative-AI appearance controls, attribution/factuality and identifying Search traffic in analytics. Recheck the canonical guide rather than relying on older standalone AI-features pages. Source: https://developers.google.com/search/updates

## Performance
- Core Web Vitals: https://web.dev/articles/vitals
- Core Web Vitals thresholds methodology: https://web.dev/articles/defining-core-web-vitals-thresholds
- Google Search Core Web Vitals: https://developers.google.com/search/docs/appearance/core-web-vitals
- Current good thresholds at the 75th percentile: LCP <= 2.5 s, INP <= 200 ms, CLS <= 0.1. Segment mobile and desktop where data supports it. Use field data for user experience and lab tools for diagnosis.

## Frontend engineering and QA
- MDN Web Docs: https://developer.mozilla.org/
- React: https://react.dev/learn
- Next.js: https://nextjs.org/docs
- Storybook: https://storybook.js.org/docs
- Playwright: https://playwright.dev/docs/intro
- axe-core: https://github.com/dequelabs/axe-core

## Video and short-form platforms
- YouTube Shorts upload guidance: https://support.google.com/youtube/answer/12779649
- YouTube three-minute Shorts policy: https://support.google.com/youtube/answer/15424877
- Current YouTube guidance permits square or vertical Shorts up to three minutes. Shorts over one minute with an active third-party Content ID claim can be blocked globally. Check current rules and music rights before each release; platform policies can change.

## Creative production and rights
- W3C Images Tutorial: https://www.w3.org/WAI/tutorials/images/
- W3C Media Accessibility: https://www.w3.org/WAI/media/av/
- W3C Internationalization: https://www.w3.org/International/
- MDN prefers-reduced-motion: https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion
- Creative Commons license chooser and license explanations: https://creativecommons.org/choose/ and https://creativecommons.org/licenses/
- U.S. Copyright Office AI initiative (US-specific policy context; not legal advice for other jurisdictions): https://www.copyright.gov/ai/
- EBU R 128 loudness recommendation: https://tech.ebu.ch/publications/r128

## Targeted standards review — 2026-12-06
- W3C's current WCAG overview continues to recommend using WCAG 2.2 as the latest published WCAG 2 standard. WCAG 2.2 remains a W3C Recommendation; the WCAG 3.0 material is a Working Draft and must not be treated as a conformance standard. Re-check the W3C status page before each policy or product release.
- WCAG 2.2 includes requirements relevant to text alternatives, captions, audio description, adaptable structure, motion and interaction. Use the normative Recommendation and its understanding documents; automated scans alone do not establish conformance.
- This review verified the W3C accessibility status pages on 2026-12-06. It did not constitute a full refresh of every framework, platform, privacy or media policy link elsewhere in this register.

Primary status references:
- WCAG 2 overview and version status: https://www.w3.org/WAI/standards-guidelines/wcag/
- WCAG 2.2 Recommendation: https://www.w3.org/TR/WCAG22/
- WCAG 2.2 Understanding documents: https://www.w3.org/WAI/WCAG22/Understanding/
- W3C WAI news and WCAG 3 Working Draft status: https://www.w3.org/WAI/

## Evidence policy
For every important rule, record:
- Claim and recommended action
- Primary source URL and exact section
- Publication/update date and date checked
- Applicable browser, framework, search engine or platform
- Confidence: standard / official guidance / research finding / practitioner heuristic / hypothesis
- Observable acceptance criterion and test method
- Limitations, jurisdiction and exceptions

## Research queue
- Current CSS, HTML, browser and framework behavior
- Design token interoperability and governance
- Current image, font and media optimization
- AI search visibility measurement across providers
- Consent-aware analytics and Indian/target-market privacy obligations
- Motion and 3D without accessibility/performance regressions
- Video platform policies, captions, rights and recommendation analytics

## Expanded official-source review — 2026-12-06

This is a bounded verification pass of the high-impact official sources used by UDI. It checks the current primary documentation/status pages and records implementation implications; it is not a legal opinion, exhaustive browser compatibility matrix or guarantee that every linked subpage is current.

### Frontend framework and test tooling
- React's official version page lists React 19.3 as the latest version; the React team published the 19.3 release on 2026-09-09. Do not assume a project's installed version is the latest: pin and test the project's actual dependency versions. Sources: https://react.dev/versions and https://react.dev/blog/2026/09/09/react-19-3
- Next.js documentation remains organized around both App Router and Pages Router; App Router uses React features including Server Components and Suspense. Check the versioned/project-installed Next.js behavior rather than copying examples from an unpinned docs page. Sources: https://nextjs.org/docs and https://nextjs.org/docs/app
- Playwright documents Chromium, Firefox and WebKit projects and notes that browser binaries are version-coupled to the installed Playwright release. CI should install the browser binaries matching the lockfile-pinned Playwright version. Sources: https://playwright.dev/docs/intro and https://playwright.dev/docs/browsers
- axe-core describes itself as an automated accessibility engine, and explicitly states that automated checks do not detect all WCAG issues; incomplete results and manual review remain necessary. Use it as one layer in a broader keyboard, screen-reader, zoom/reflow and content review. Sources: https://github.com/dequelabs/axe-core and https://github.com/dequelabs/axe-core/blob/develop/doc/API.md
- MDN remains a practical reference for open web technologies and accessibility behavior; use normative standards and browser-vendor documentation when a decision depends on a specific conformance requirement or implementation detail. Sources: https://developer.mozilla.org/en-US/docs/MDN/index.html and https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Accessibility/CSS_and_JavaScript

### Structured data
- Schema.org's latest published release is 30.1, dated 2026-09-16. Treat schema.org as a shared vocabulary, not a ranking guarantee; validate markup against the intended consumer's current requirements. Sources: https://schema.org/version/latest and https://schema.org/docs/releases.html

### Video platform policy
- YouTube's current help pages state that square or vertical uploads up to three minutes can qualify as Shorts. A Short longer than one minute with an active Content ID claim is blocked globally. Confirm music and other third-party rights before publishing; do not infer that platform eligibility grants rights to the underlying media. Sources: https://support.google.com/youtube/answer/12779649 and https://support.google.com/youtube/answer/15424877

### India — Digital Personal Data Protection framework
- MeitY's Gazette notification G.S.R. 843(E), dated 13 November 2025, phases commencement of the DPDP Act: some provisions commenced on publication, one set is scheduled one year later, and the principal processing/obligations provisions in sections 3–17 are scheduled eighteen months after publication. Do not describe every substantive obligation as already effective on 13 November 2025. Source: https://www.meity.gov.in/static/uploads/2025/11/c56ceae6c383460ca69577428d36828b.pdf
- MeitY's Gazette notification G.S.R. 846(E), dated 13 November 2025, phases commencement of the DPDP Rules: Rules 1, 2 and 17–21 commenced on publication; Rule 4 is scheduled after one year; Rules 3, 5–16 and 22–23 are scheduled after eighteen months. Check subsequent Gazette amendments/corrigenda and commencement notices before relying on any date. Source: https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf
- For a product that processes personal data in India, maintain data minimization, purpose limitation, transparent notice, security, retention/deletion and rights workflows as design requirements, but obtain jurisdiction-specific legal review before making a compliance claim. Primary legal texts and commencement notices take precedence over summaries. The phased schedule above means implementation deadlines must be mapped to the specific provision, not generalized.

### Additional sources checked — 2026-12-06
- Google Search Central's updates page records a 2026-12-02 consolidation of AI-features documentation into the AI optimization guide. Revisit the canonical guide for current generative-AI search guidance and analytics. Source: https://developers.google.com/search/updates
- Core Web Vitals remain LCP, INP and CLS, with current good thresholds of LCP <= 2.5 s, INP <= 200 ms and CLS <= 0.1 at the 75th percentile. These are field-oriented thresholds; use real-user monitoring where available, not only local Lighthouse scores. Sources: https://web.dev/articles/vitals and https://web.dev/articles/defining-core-web-vitals-thresholds
- MDN documents `prefers-reduced-motion: reduce` as the media-query value for honoring a user's reduced-motion preference. Keep the CSS media feature as the broadly compatible baseline; MDN's newer programmatic User Preferences API is marked experimental and must not be treated as production-baseline functionality. Sources: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/%40media and https://developer.mozilla.org/en-US/docs/Web/API/User_Preferences_API
- Creative Commons' CC BY 4.0 deed requires appropriate credit, a license link and an indication of changes; other CC licenses have different conditions, so identify the exact license for each asset. Source: https://creativecommons.org/licenses/by/4.0/deed.en
- The U.S. Copyright Office AI initiative publishes reports in parts; the current page identifies Parts 1 and 2 as published and Part 3 as a pre-publication version. This is U.S.-specific policy context, not a statement of Indian law. Source: https://www.copyright.gov/ai/
- EBU R 128 version 5.0 (November 2023) recommends average programme loudness of -23 LUFS and use of Loudness Range and Maximum True Peak Level descriptors. Treat this as an EBU broadcast recommendation, not a universal platform delivery specification. Source: https://tech.ebu.ch/publications/r128

### Review limitations and follow-up
- This pass checked official React, Next.js, Playwright, axe-core, MDN, Schema.org, YouTube and MeitY sources, plus Google Search Central's December 2026 documentation update log, Core Web Vitals, MDN reduced-motion guidance, the CC BY 4.0 deed, the U.S. Copyright Office AI initiative and EBU R 128. It did not revalidate Storybook documentation or browser-vendor-specific implementation/compatibility pages.
- Volatile release numbers and platform policies must be checked again before a real project release. Keep dependency lockfiles and CI browser versions authoritative for reproducible builds.
- Legal interpretation and applicability remain outside this library's automated acceptance criteria; the source register is technical research support, not legal advice.
