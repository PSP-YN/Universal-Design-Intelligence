# Claim review — A Web for Everyone, Chapter 12: The Future: Design for All (2026-12-07)

**Review type:** assistant-assisted, selected-claim source comparison and current W3C guidance cross-check.  
**Source:** Sarah Horton and Whitney Quesenbery, *A Web for Everyone: Designing Accessible User Experiences* (2014), supplied PDF.  
**Source locator:** Chapter 12 opener, PDF physical p. 228 (image-checked in the chapter locator register); reviewed chapter text PDF physical pp. 229–236 (printed pp. 210–217).  
**Review boundary:** seven selected claim areas from the closing chapter; not a line-by-line audit of every quotation, cited contributor, figure or historical technology example.

## Decision summary

| # | Claim area | Decision | Current qualification |
|---|---|---|---|
| 1 | A web for everyone should support flexible choices of interaction and presentation | Retain, clarify | User choice is valuable; no single mode or preference fits everyone, and customization must not be a substitute for accessible defaults |
| 2 | Accessibility should be ubiquitous in mainstream platforms, browsers, devices and development infrastructure | Retain, strengthen | Platform support is an enabling layer, not a guarantee; application content, workflows, settings, updates and assistive-technology interoperability still require testing |
| 3 | Accessibility belongs in the ordinary work process and should be treated as a shared responsibility | Retain, operationalize | Shared responsibility requires named accountability, skills, resources and lifecycle gates; avoid responsibility diffusion |
| 4 | Awareness and understanding grow when disabled people are included in research, education and professional practice | Retain, strengthen | Participation must be accessible, compensated and influential; do not treat a few participants or personas as representative of all disabled people |
| 5 | Accessibility should be part of mainstream technology and infrastructure, not an expensive optional add-on | Retain, qualify | Mainstream features can lower barriers and cost, but they do not replace specialized assistive technology, user choice, platform compatibility or context-specific accommodations |
| 6 | Accessibility should “just work” and be invisible | Retain as low-friction outcome, reject literal invisibility | Reduce avoidable friction, but keep user controls, accommodations, status and alternatives discoverable; do not erase disability-specific needs or user agency |
| 7 | Do not launch until the product is accessible | Retain as a release principle, reject literal absolutism | Define scope and target conformance; block release for known critical access barriers, verify fixes, and document residual risk. No finite test proves universal usability for every person |

## Claim-level findings

### 1. Flexible interaction and presentation — retain, clarify

**Source:** printed pp. 210–211; PDF physical pp. 229–230. The chapter's first future theme is flexibility: people should have options for how they interact with and perceive information, including different input and presentation modes. It imagines affordable technology that lets people consume, view, hear or feel information in ways that suit them.

**Assessment:** This is a durable user-agency principle, not a requirement that every product implement every possible modality or expose a separate customization panel for every preference. Provide robust semantic content and operable controls that work with supported input/output modalities; preserve user and platform settings; avoid overriding zoom, text spacing, contrast preferences, reduced motion, captions or assistive-technology behavior. User-selected alternatives should be equivalent for the task, not degraded parallel experiences. Preferences differ and can conflict, so test representative combinations and allow users to retain control. WCAG 2.2 supplies testable web-content criteria, but does not claim to satisfy every individual need.

**Acceptance checks:** Identify key tasks and relevant input/output modalities; verify keyboard, touch and assistive-technology operation; test text resize/reflow and user preference settings; ensure no forced interaction mode; preserve equivalent task completion and state across supported alternatives; record unsupported combinations and workarounds.

### 2. Mainstream accessibility infrastructure — retain, strengthen

**Source:** printed pp. 211–214; PDF physical pp. 230–233. The chapter argues for accessibility support in operating systems, browsers, authoring toolkits, templates and mainstream products. It describes platform-level accessibility features and the benefits of reducing dependence on separate tools that may be costly or disrupted by product changes.

**Assessment:** Mainstream platform features can reduce cost and make accessibility more available, but the claim should not be read as “platform support makes every app accessible” or “specialized assistive technology will no longer matter.” The web stack, application semantics, interaction design, content and vendor implementation must still expose usable information and controls. W3C's WCAG2ICT guidance helps interpret WCAG 2 for native apps, software and documents, but it is informative rather than normative and explicitly notes that WCAG 2 does not cover every non-web ICT need. Interoperability can fail across browser/OS versions, input modes, accessibility APIs and assistive technologies; regression testing is necessary after platform or framework changes.

**Acceptance checks:** Test application workflows on supported OS/browser/device combinations; verify semantic exposure and accessibility API behavior; test with relevant assistive technologies; preserve user settings; assess update regressions; do not remove specialized alternatives solely because a mainstream feature exists.

### 3. Accessibility embedded in ordinary work — retain, operationalize

**Source:** printed pp. 211–212 and 215; PDF physical pp. 230–231 and 234. Contributors argue that accessibility should be part of quality and design from the beginning rather than a final feature or one-off task. The chapter presents standards as a foundation and connects accessibility to ordinary design, engineering and release practice.

**Assessment:** The lifecycle principle is sound. “Everyone is responsible” is useful only when translated into explicit roles and decision rights. Assign a directly accountable owner; define responsibilities for research, product, design, engineering, content, QA, procurement and leadership; fund remediation; and place checks at design, implementation, content publication and release. Accessibility should be part of the definition of done and change-management process, not merely a checklist appended at launch. WCAG conformance is a measurable technical target for web content, not a complete definition of quality or universal usability.

**Acceptance checks:** Name an accountable owner; include accessibility requirements in product briefs, design reviews, component acceptance, content workflows and release criteria; maintain a defect register and remediation ownership; test changed components and workflows; verify that release decisions consider severity and user impact.

### 4. Awareness, education and participation by disabled people — retain, strengthen

**Source:** printed pp. 212–213 and 215; PDF physical pp. 231–232 and 234. The chapter recommends learning directly from disabled people, welcoming them into usability research and broadening accessibility education across design, computer science, engineering, psychology, communications and business.

**Assessment:** The direction is strong, but “get to know more people with disabilities” must not become informal exposure or token participation. Research must be accessible to participants, use appropriate accommodations, compensate participants where feasible, protect privacy, and demonstrate how findings influence priorities and design. A small formative study can reveal serious barriers but cannot represent every disability, age, language, culture, device, context or intersection. Personas and simulations do not replace direct participation. Accessibility education should be role-specific and paired with practice, feedback and ongoing learning.

**Acceptance checks:** Recruit disabled participants across relevant tasks and access needs; make recruitment, consent and sessions accessible; budget and compensate fairly; document who was included and excluded; show how findings changed decisions; supplement individual studies with ongoing feedback and broader evidence; assess staff capability through practical work.

### 5. Mainstream features versus specialist assistive technology — retain, qualify

**Source:** printed pp. 213–214; PDF physical pp. 232–233. The chapter argues that built-in features can move capabilities from costly specialist products into devices and software people already use, reducing dependence on fragile, expensive or difficult-to-maintain add-ons.

**Assessment:** This is a useful equity and infrastructure goal, but not a reason to assume mainstream features can replace specialist tools. People may need or prefer dedicated screen readers, switch access, refreshable braille, alternative keyboards, augmentative communication or other specialized technologies. A mainstream feature may be insufficient for a particular task, language, environment or impairment; its quality and availability vary by platform. Avoid universal claims about price or availability without current, local evidence. The correct design target is interoperability, user choice and equivalent task access, not the disappearance of specialist tools.

**Acceptance checks:** Test with both built-in platform features and relevant specialist assistive technologies; verify interoperability after updates; avoid blocking assistive-technology APIs or user settings; document minimum platform versions and known limitations; provide alternatives when a built-in feature cannot complete the task.

### 6. “Invisible” accessibility and experiences that simply work — retain as low-friction outcome, reject literal invisibility

**Source:** printed p. 211; PDF physical p. 230. One of the four future themes is that accessibility should be “invisible,” like good design: it should not draw unnecessary attention or require special consideration simply to use the product.

**Assessment:** Interpret this as reducing avoidable friction, not hiding accessibility features or making disability and accommodations invisible. Users may need discoverable controls for captions, text size, contrast, motion, input methods, language or alternative formats. Assistive-technology support, preference controls, help and feedback routes must remain available and understandable. A product can feel seamless for one user while being unusable for another; “invisible” is therefore an experience aspiration, not a universal acceptance criterion. Do not use it to justify removing customization or specialist support, or to imply that users should not identify accessibility needs.

**Acceptance checks:** Keep accessibility settings and alternatives discoverable; ensure user preferences are not silently overridden; test that reduced-friction defaults still expose needed controls and status; verify that help and accommodation routes remain available; validate the experience with disabled participants rather than judging “invisibility” from a designer's perspective.

### 7. “Don’t launch until it’s accessible” — retain as a release principle, reject literal absolutism

**Source:** printed pp. 215–217; PDF physical pp. 234–236. The chapter argues that basic barriers can prevent people from using a product, that standards are a foundation rather than the entire job, and that accessible content (including headings, image alternatives, captions and transcripts) should be present at launch rather than deferred.

**Assessment:** Treat this as a strong release-quality principle, not a claim that a product can be proven accessible to every person in every context before any launch. Define the product scope, conformance target, representative workflows, supported platforms and evaluation methods. Block release for unresolved critical barriers that prevent access to essential tasks or create material safety, legal, financial or privacy risk. Verify remediation, record accepted residual issues and publish accurate limitations and contact routes. A WCAG 2.2 conformance claim applies to a defined scope and conformance level; it is not proof that every disabled person can use every feature. WCAG 3 remains an incomplete Working Draft in September 2026; W3C explicitly advises meeting WCAG 2.2 now rather than treating the draft as a replacement standard.

**Acceptance checks:** Set a documented conformance target and product scope; identify critical tasks and release-blocking barrier classes; run automated and manual evaluation with assistive-technology coverage; include disabled-user task research; verify fixes on affected states and platforms; record unresolved barriers, owner, impact and mitigation; require explicit risk acceptance for any exception; re-test after updates.

## Current standards and guidance mapping

| Reference | Status/type | Application and boundary |
|---|---|---|
| WCAG 2.2 | W3C Recommendation | Current stable technical standard for web content; testable success criteria at Levels A, AA and AAA; not a guarantee of every individual need |
| WCAG 3 | W3C Working Draft (September 2026) | Incomplete and subject to change; not a replacement conformance target; W3C recommends meeting WCAG 2.2 now |
| WCAG2ICT | W3C Group Note, informative | Guidance on applying WCAG 2 to non-web documents and software; not normative and not complete coverage of every ICT accessibility need |
| WAI Accessibility Fundamentals | W3C WAI guidance | Introductory and educational material; supports shared understanding but is not a conformance standard |

## Evidence and limitations

- Reviewed the supplied PDF text layer for the complete chapter body, PDF physical pp. 229–236 (printed pp. 210–217), plus the chapter opener at physical p. 228. The opener's heading and locator are image-checked in the chapter locator register; this selected-claim pass did not inspect every figure or quotation image.
- Current-source cross-check used W3C's WCAG 2 Overview, WCAG 2.2 Recommendation, WCAG 3 Introduction and September 2026 Working Draft status, and WCAG2ICT overview. These distinguish current stable web-content criteria, non-web informative guidance and an evolving draft.
- Technology examples in the book (including named devices, operating systems, voice assistants, browser features and media platforms) describe the 2014 context. They are not evidence of present-day feature availability, quality, compatibility, price or support. Verify current vendor/platform documentation and test actual configurations before using such examples in product decisions.
- No product, platform, assistive technology, accessibility API, participant research session, release gate or conformance audit was tested. Acceptance checks are proposed criteria, not observed results. No claim is made that a specific product is accessible or that any legal requirement applies in a particular jurisdiction.
- This is an assistant-assisted selected-claim review, not owner/editor acceptance. Keep manifest `claim_review`, `reviewer` and `reviewed_on` states unchanged (`not_started`) until human review is performed.

## Primary references

- W3C WAI, [WCAG 2 Overview](https://www.w3.org/WAI/standards-guidelines/wcag/) — status and use of WCAG 2.2.
- W3C, [Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/wcag/) — normative success criteria and conformance scope.
- W3C WAI, [WCAG 3 Introduction](https://www.w3.org/WAI/standards-guidelines/wcag/wcag3-intro/) — draft status and advice to use WCAG 2.2 now.
- W3C, [WCAG 3 Working Draft (September 2026)](https://www.w3.org/TR/2026/WD-wcag-3.0-20260910/) — current evolving draft; not a Recommendation.
- W3C WAI, [WCAG2ICT Overview](https://www.w3.org/WAI/standards-guidelines/wcag/non-web-ict/) — informative application guidance for non-web ICT and explicit coverage limitations.
- W3C WAI, [Accessibility Fundamentals](https://www.w3.org/WAI/fundamentals/) — foundational education and shared understanding.
