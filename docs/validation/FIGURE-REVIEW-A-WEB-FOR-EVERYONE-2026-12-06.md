# Figure and Example Review — A Web for Everyone

**Review date:** 2026-12-06  
**Method:** Assistant-assisted visual inspection of embedded PDF page images, paired with the adjacent extracted source text.  
**Scope:** Chapter 2 persona illustrations and representative figure/example pages from Chapters 3–11. This is an inspection record, not independent human acceptance or a complete audit of every image in the book.

## What was inspected

| Chapter | PDF pages inspected | Visual material / evidence |
|---|---:|---|
| 2 — People First | 36–53 | Eight persona illustrations and accompanying persona descriptions. The illustrations depict varied interaction contexts and assistive technologies; they are illustrative, not evidence that the persona set represents the population. |
| 3 — Clear Purpose | 60–64 | WordPress Twenty Ten theme and accessible child-theme comparison; Twitter-era interface versus EasyChirp alternative. The examples visually support small structural changes such as stronger focus/contrast, skip links and headings, but are dated products and screenshots. |
| 4 — Solid Structure | 76–80 | Wikipedia source-order example, CSS Zen Garden alternate presentations, screen-reader heading list and same-markup presentation examples. These demonstrate that reading order and semantic structure are not reliably inferred from visual appearance. |
| 5 — Easy Interaction | 89–99 | Form label, accordion-style pizza order, error messaging, VoiceOver instructions, drag-and-drop interaction, CSS example and adapted Kindle controls. The examples reinforce native labels, actionable errors, keyboard/assistive operation and alternatives to precision-dependent drag actions. |
| 6 — Helpful Wayfinding | 113–116 | Skip-link targets, accessible content/navigation layout and map directions. The skip-link diagram is a useful visual explanation; the map screenshot is a dated interface and does not itself establish accessible map use. |
| 7 — Clean Presentation | 128–141 | Reader/customized page view, grayscale and color examples, table presentation, text spacing/line-height and Read Regular type specimen. The visuals show that presentation changes can affect readability; they do not establish a universally preferred font or spacing value. |
| 8 — Plain Language | 153–163 | Risk-result page, layered information, reading/scanning examples, summary/key-points blocks, Easy Read comparison and education statistics visualization. The examples support content hierarchy and alternative representations; the statistical graphic is dated and must not be reused as current demographic evidence. |
| 9 — Accessible Media | 171–186 | Website/media example, redundant color cues and symbol system, image/long-description examples, captions, transcript and accessible video/presentation examples. The examples demonstrate the need for context-appropriate alternatives, not merely an `alt` attribute or transcript link. |
| 10 — Universal Usability | 196–204 | Cost/benefit and satisfaction/frustration model, VoiceOver output, form controls, reward/status indicators, mobile game and account-onboarding examples. These illustrate feedback and progressive disclosure, but the satisfaction/frustration model is conceptual, not a validated quantitative instrument. |
| 11 — In Practice | 220–222 | Link insertion dialog and adjacent content-management example. The screenshot illustrates a content-authoring workflow, not a modern accessibility-management system. |

## Findings that change or constrain the synthesis

1. **Persona art is not user research.** The eight illustrated personas are a memory aid paired with ability, aptitude and attitude descriptions. They should not be treated as representative user segments or as a substitute for recruiting and testing with disabled people. This is consistent with the source's own warning that a small persona set cannot represent everyone.
2. **Examples are strongly time-bound.** WordPress 3.0, Twitter-era layouts, older iOS VoiceOver screens, Flash-era references, old maps, older CMS interfaces and historic statistics are evidence of the book's argument in its 2014 context, not current product recommendations. The synthesis must retain this boundary.
3. **Accessibility is often structural, not cosmetic.** The examples of source order, headings, skip links, form labels, focus and captions show that visual polish alone cannot demonstrate accessibility. The source's screenshots should be translated into current semantic and assistive-technology behavior, not copied as UI patterns.
4. **Visual simplification needs a task test.** EasyChirp, reader views, Easy Read and layered-content examples are useful prompts, but a simpler-looking interface is not automatically more usable for every person. Validate the actual task, content and assistive-technology experience.
5. **Color and typography examples need current validation.** The redundant color/symbol examples are directionally useful. The book's contrast thresholds, typeface examples and spacing heuristics are historical guidance; validate actual text/non-text contrast, zoom/reflow and user settings against current WCAG and platform guidance.
6. **Alt text is contextual.** The image examples include decorative, linked, complex and informative visuals. Alternative text should communicate the image's role in context; complex diagrams may require a longer equivalent explanation. A blanket instruction to describe every image literally would be incorrect.
7. **The chapter 10 satisfaction/frustration graphic is a conceptual model.** Do not present its axes or quadrants as a measured UX score or empirically calibrated framework without independent evidence.

## Corrections / additions to UDI knowledge

- Keep the Chapter 2 warning that personas are synthesized aids, and add an explicit visual-review caution: do not infer ability or user behavior from illustration alone.
- In visual-design recommendations, distinguish the principle (flexible presentation and clear hierarchy) from the source's period-specific screenshots, font specimen and numerical heuristics.
- In media recommendations, branch by image purpose: decorative, informative, functional/linked, and complex data/diagram. Provide extended description where the concise alternative cannot preserve the content.
- In interaction recommendations, include an explicit alternative to drag-and-drop and verify that status, error and success feedback is available nonvisually.
- Treat all historic statistics and named product screenshots as contextual examples only. Require current primary sources before citing contemporary prevalence, product behavior or standards conformance.

## Coverage and limitations

- The review inspected the persona illustrations and the figure/example pages listed above. It did not visually inspect every full-page illustration, every screenshot crop, or every table in the entire PDF.
- Some pages contain embedded images extracted by the PDF reader; some examples are rendered as text or vector content. Adjacent text was used to interpret each image.
- This is not a formal accessibility audit of the historic products shown. The screenshots cannot establish current behavior, source markup, keyboard operation, screen-reader output or conformance.
- No `figure_review`, `source_text_review` or `claim_review` manifest state was changed. Those fields remain human-review workflow states. This assistant-assisted review must not be represented as owner sign-off.

## Next actions

1. Owner/editor reviews this figure audit and accepts, rejects or amends its findings.
2. Update the research ledger only after that human review; keep claim-level review distinct from figure inspection.
3. Continue source verification with the next high-value synthesis after the owner accepts the current source's text and figure notes.
