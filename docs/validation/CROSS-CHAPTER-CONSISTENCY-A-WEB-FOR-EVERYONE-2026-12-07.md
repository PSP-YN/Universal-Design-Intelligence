# Cross-chapter consistency review — A Web for Everyone (2026-12-07)

**Purpose.** Consolidate the 12 chapter syntheses and seven selected-claim reviews into one internally consistent set of accessibility design rules for UDI. This is a secondary synthesis of the supplied 2014 book and the existing assistant-assisted reviews; it is not a new source-text audit or product evaluation.

## Scope and method

Reviewed all 12 chapter sections in `research/notes/A-WEB-FOR-EVERYONE-CHAPTER-SYNTHESIS.md`, with focused claim-review reports for Chapters 5 and 7–12. Chapters 1–4 and 6 were considered from their chapter-level evidence/synthesis/apply/check records; they do not yet have separate selected-claim reports. The cross-check preserves distinctions among normative standards, informative guidance, practitioner heuristics, governance controls and empirical research. It resolves apparent tensions by specifying when a principle applies and what evidence is needed.

| Theme | Chapter evidence | Claim-review support | Evidence class | Integrated decision for UDI |
|---|---|---|---|---|
| People, goals and context | 1–3 | Ch10, Ch11, Ch12 | Research practice / design principle | Start from real tasks, context and access needs. Personas are prompts, not representative evidence or substitutes for disabled-user research. |
| Semantic structure and operability | 4–6 | Ch5 interaction | WCAG criteria + implementation guidance | Use native semantics, meaningful source order, keyboard access, visible focus, programmatic names/roles/states and robust navigation. Apply current WCAG criteria to the relevant web-content scope. |
| Visual flexibility and presentation | 7 | Ch7 presentation | WCAG criteria + design heuristics | Preserve content and function under zoom, reflow, text-spacing overrides and user preferences. Responsive breakpoints, grayscale checks and font choices are techniques, not conformance evidence. |
| Plain language and comprehension | 8 | Ch8 plain language | Editorial heuristic + limited WCAG criteria | Optimize for audience task success and comprehension, not a fixed grade level. Readability formulas are triage signals; test realistic content with intended readers. Keep WCAG criterion levels explicit. |
| Media and sensory alternatives | 9 | Ch9 accessible media | WCAG criteria + content practice | Select alternatives by purpose: decorative, functional, complex, synchronized audio/video. Captions, transcripts and audio description are distinct; one does not automatically replace another. |
| Usability, feedback and recovery | 10 | Ch10 universal usability | WCAG criteria where applicable + interaction heuristics | Make state perceivable and actions recoverable. Do not label every disclosure or progress change a WCAG status message; SC 4.1.3 applies only to qualifying status messages. Reversibility is a heuristic, not a universal criterion. |
| Lifecycle, ownership and release | 11–12 | Ch11 integrated process, Ch12 future/design-for-all | Governance + research practice | Assign named accountability, budget and lifecycle checks. Automated evaluation, manual/AT evaluation and disabled-user research are complementary. Release gates should block critical barriers against a defined scope and target, while recording residual risk. |
| Platform support and user choice | 3, 7, 9, 12 | Ch7, Ch9, Ch12 | Platform guidance + design principle | Build accessible defaults and preserve user settings; customization and mainstream OS features supplement, not replace, semantic application design, specialist AT interoperability or equivalent alternatives. |

## Confirmed alignments

1. **Accessibility is lifecycle quality.** Chapters 1, 3, 11 and 12 converge on designing in accessibility rather than treating it as launch cleanup. The operational consequence is named ownership and checkpoints in discovery, design, implementation, content, QA, release and maintenance.
2. **People and standards are complementary.** Chapters 1–2 and 10–12 support combining standards-based evaluation with research and task testing. Conformance does not establish that people can successfully complete their goals; a small user study does not establish conformance either.
3. **Meaning must survive modality and presentation changes.** Chapters 4–9 converge on semantic structure, nonvisual access, clear language, flexible presentation and contextual media alternatives. Visual appearance alone cannot carry essential relationships or instructions.
4. **User agency matters.** Chapters 3, 5, 7, 10 and 12 support control over interaction, presentation, motion, time and recovery. This is not a mandate to build every conceivable mode; support the product's relevant tasks and preserve user/platform preferences.
5. **Reusable systems need governance.** Chapters 4 and 11 support semantic components, templates and shared assets, while Chapter 11's review qualifies reuse: a flawed shared pattern can multiply defects. Version, test and maintain shared components.

## Tensions resolved into explicit rules

### Accessible defaults versus customization

Do not force users to configure an accessibility mode before the product becomes usable. Ship accessible semantic defaults, respect browser/OS preferences, and provide discoverable controls where product-specific choice is needed. Customization must not mask missing baseline support or produce a degraded parallel path.

### Universal design versus individual variation

“Universal” describes an inclusive design ambition, not proof that one interface works for everyone. Prefer a shared inclusive path where it meets the task; provide equivalent alternatives or accommodations where it does not. Test alternatives for parity, discoverability and maintenance rather than assuming a hierarchy is always correct.

### Invisible accessibility versus discoverability

Interpret “invisible” as low-friction operation, never as hidden settings, accommodations, status, help or alternatives. Users must be able to find and control the features they need.

### Progressive disclosure versus perceivable state

Disclosure is an interaction strategy, not a standalone WCAG success criterion. Exposed content must remain in a meaningful reading/focus order and its control state must be programmatically determinable. A state change is not automatically a WCAG 4.1.3 status message; apply that criterion only to qualifying messages that do not take focus.

### Reversibility versus consequential authorization

Use undo, previews and reversible steps for routine, low-risk actions when recovery is reliable and discoverable. Do not remove confirmation or authorization for irreversible, external, financial, legal, privacy-sensitive or safety-critical actions merely to reduce friction. Choose safeguards based on consequence and the applicable requirements.

### Readability versus precision

Plain language is audience- and task-relative. Simplify structure and wording without deleting essential qualifications, technical meaning or legal/financial consequences. A readability score cannot establish comprehension; test actual content and decisions.

### Media alternatives versus substitution

Alt text, extended descriptions, captions, transcripts, audio description and sign-language interpretation solve different problems. Choose by content type and purpose. In particular, a transcript is not automatically a substitute for synchronized captions, and a short alt attribute is not an adequate substitute for a complex chart explanation.

### Conformance versus usability and release readiness

Use WCAG conformance as a defined technical target for web content, not as a guarantee of universal usability. Combine automated scans, manual inspection, keyboard testing, assistive-technology checks and research with disabled people. A release gate must state scope, target, critical-task coverage, blocker severity, fix verification and accepted residual risks.

## Standards and evidence taxonomy

- **Normative web-content standard:** WCAG 2.2 is the current stable W3C Recommendation used by these reviews. Cite the exact success criterion, conformance level and applicable scope; do not turn a heuristic into a WCAG requirement.
- **Draft:** WCAG 3 is an evolving Working Draft, not a replacement conformance target. The September 2026 W3C status advises meeting WCAG 2.2 now.
- **Informative non-web guidance:** WCAG2ICT helps interpret WCAG 2 for non-web documents and software, but is non-normative and does not cover every ICT accessibility need.
- **Distinct authoring-tool standard:** ATAG 2.0 addresses authoring-tool UI accessibility (Part A) and support for producing accessible content (Part B); it is not interchangeable with WCAG for end-user content.
- **Evaluation methodology and guidance:** WCAG-EM 2.0 and WAI evaluation/tool/user-involvement guidance support evaluation practice; they are not certifications and do not replace the relevant normative requirements.
- **Heuristics and governance:** progressive disclosure, undo, typography preferences, team training, procurement policy and release governance are valuable practices, but should not be represented as WCAG success criteria unless a specific criterion applies.

## UDI accessibility design framework — actionable rules

1. **Define scope and critical tasks.** Record surfaces, user groups, content, supported platforms, essential tasks, applicable standard/version and target level.
2. **Research access needs early.** Include disabled people in accessible, appropriately compensated research where feasible; document who participated, accommodations, exclusions and resulting design decisions. Treat personas as hypotheses.
3. **Build semantic foundations.** Prefer native elements; maintain meaningful source and focus order; label controls; expose names, roles, values and state; support keyboard and relevant non-pointer operation.
4. **Preserve user control.** Respect zoom, text spacing, contrast and motion preferences; provide visible focus and discoverable settings; avoid forced modes and unexpected context changes.
5. **Design content for comprehension.** Use task-oriented hierarchy, meaningful headings/links, precise plain language and contextual help. Test realistic content rather than relying on readability scores.
6. **Provide purpose-fit alternatives.** Review images, charts, audio, video, captions, transcripts and descriptions individually. Validate timing, accuracy, discoverability and equivalence.
7. **Make state and recovery perceivable.** Communicate progress, errors and outcomes through visual and programmatic channels; distinguish ordinary disclosure from status messaging; provide safe recovery proportionate to consequence.
8. **Govern shared assets.** Assign owners and versioning to components, templates, content patterns and media assets. Regression-test shared changes so reuse does not propagate defects.
9. **Evaluate with complementary evidence.** Combine automated checks, expert/manual review, keyboard and assistive-technology testing, and disabled-user task research. Track defects to verified resolution.
10. **Gate release transparently.** Define blockers for critical task barriers; verify fixes; record known limitations, owners, mitigations and explicit risk acceptance. Re-evaluate after material changes.

## Acceptance evidence for UDI

A UDI-derived design review should not be marked “passed” until it contains: (a) a scoped WCAG 2.2 target and criterion-level findings; (b) task-based keyboard and assistive-technology results on named configurations; (c) zoom/reflow/text-spacing and relevant preference checks; (d) media/content alternative checks where applicable; (e) disabled-user research evidence or a clearly stated reason it is not yet available; (f) defect severity, owner, fix and retest; and (g) release-risk disposition. Automated scores alone are insufficient.

## Limitations and disposition

- The source book was published in 2014. Its WCAG 2.0 mappings, product examples, platform claims, tools, prices and legal/procurement references are historical unless independently verified.
- Selected-claim reviews cover Chapters 5 and 7–12; Chapters 1–4 and 6 are represented by chapter synthesis, not equivalent claim-by-claim review. The report is not a complete audit of every sentence, figure, case study or cited contributor.
- No UDI product, project interface, codebase, media player, assistive-technology workflow, organizational process, procurement decision, release gate or user session was tested. All acceptance checks above are proposed criteria, not observed results.
- This is assistant-assisted synthesis. Human editorial acceptance remains open; do not change manifest human review states from `not_started`.

## Primary references

- W3C, [WCAG 2.2](https://www.w3.org/TR/WCAG22/) — normative web-content success criteria.
- W3C WAI, [WCAG 2 Overview](https://www.w3.org/WAI/standards-guidelines/wcag/) — current WCAG 2 status.
- W3C WAI, [WCAG 3 Introduction](https://www.w3.org/WAI/standards-guidelines/wcag/wcag3-intro/) — draft status and advice to use WCAG 2.2 now.
- W3C WAI, [WCAG2ICT Overview](https://www.w3.org/WAI/standards-guidelines/wcag/non-web-ict/) — informative non-web guidance and limitations.
- W3C, [ATAG 2.0](https://www.w3.org/TR/ATAG20/) — authoring-tool accessibility.
- W3C, [WCAG-EM 2.0](https://www.w3.org/TR/WCAG-EM/) — evaluation methodology.
- W3C WAI, [Selecting Web Accessibility Evaluation Tools](https://www.w3.org/WAI/test-evaluate/tools/selecting/) and [Involving Users in Evaluating Web Accessibility](https://www.w3.org/WAI/test-evaluate/involving-users/) — complementary evaluation methods.
