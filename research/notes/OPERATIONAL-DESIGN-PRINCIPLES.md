# UDI Operational Design Principles

**Status:** evidence-backed working synthesis from targeted retrieval across the private 24-book corpus. These are original operational summaries, not quotations or a claim that every book has been read cover-to-cover. Source locators are PDF extraction page indices or EPUB section identifiers; PDF indices may differ from printed page numbers. Verify the cited passage in the local source before making a high-stakes design decision.

## How an AI or designer must use this catalogue

1. Identify the user's actual task and context before selecting a layout or visual style.
2. Retrieve the relevant passages with `python3 scripts/udi_design.py research "topic" --limit 12`.
3. Apply the rule as a hypothesis to the actual product, not as a universal pattern.
4. Record the decision, why it fits, evidence strength, and a test that could disprove it.
5. Verify changing technical requirements against current official platform and standards documentation.
6. Do not copy the books' prose, examples, diagrams or page layouts. Synthesize the underlying principles into original product decisions.

## Integrated cross-book decision rules

The 31 principles below are a source-linked working catalogue, not a flat set of universal requirements. Apply them through `docs/validation/CROSS-BOOK-CONSISTENCY-UNIFIED-UDI-DESIGN-FRAMEWORK-2026-12-07.md`, which reconciles the relevant design, accessibility, content, research, visual-craft and engineering sources.

1. Start from a concrete user task and evidence; keep user, business and system goals distinct.
2. Treat personas and mental models as provisional tools, not representative evidence. Include relevant abilities, contexts and people who may be excluded.
3. Optimize for successful, safe and comprehensible task completion—not minimum clicks. Preserve decision-critical information, consent and recovery.
4. Prefer familiar conventions, but validate justified departures against first-use discoverability and repeat-use efficiency.
5. Keep direct manipulation as an efficient option, not the sole path where keyboard or alternative pointer operation is needed.
6. Match undo, confirmation and authorization to impact, reversibility, privacy and domain obligations. A compensating action is not literal reversal.
7. Make feedback truthful and proportionate: visible and programmatic state, meaningful announcements, no false success, no unnecessary interruption.
8. Let visual craft serve content and hierarchy; accessibility, responsive behavior, user preferences and actual language/content constrain aesthetic choices.
9. Simplify wording without simplifying away facts, conditions, units, uncertainty or consequences.
10. Use defaults to reduce effort only when they serve users and preserve informed, discoverable choice.
11. Treat prototypes as evidence about a hypothesis, not proof of production reliability. Verify real data, persistence, latency, failure and recovery contracts.
12. Combine standards checks, manual/AT evaluation, task research, automated tests and operational evidence; never substitute one for all others.

**Conflict-resolution order:** applicable law/safety/privacy/security; normative standards and platform contracts; observed user needs; system/data truth; validated interaction model; visual/content heuristics; personal preference or novelty. A lower-level preference cannot silently override a higher-level constraint.

**Evidence labels:** mark each applied recommendation as normative, informative, research evidence, heuristic, governance or engineering contract. Record source/locator, scope, alternatives, test configuration, result and residual risk. Use “not tested” when no test occurred.

## Product framing and user research

### P01 — Begin with a concrete user task
Translate the request into a real task, its trigger, current workaround, constraints and observable success state. Design the smallest coherent flow that supports that task before expanding the screen inventory.

- Evidence: *Refactoring UI*, PDF locator 8 (feature-first design); *About Face*, PDF locator 106 (user goals in persona modeling).
- Apply: write a task statement and success condition before wireframes.
- Verify: ask a first-time user to complete the task without explaining the interface.

### P02 — Separate user goals from business and system goals
Record user, customer, business and technical goals independently. Resolve conflicts explicitly; do not disguise a business requirement as a user need.

- Evidence: *About Face*, PDF locators 106–109.
- Apply: maintain a goal matrix and state whose outcome each feature serves.
- Verify: check whether the proposed flow helps the user complete their goal, not merely the organization's desired action.

### P03 — Research real behavior, not hypothetical approval
Ask about recent concrete events, workarounds, frequency, costs and alternatives. Avoid leading questions and compliments as evidence of demand.

- Evidence: *The Mom Test*, PDF locators 46 and 64; *Observing the User Experience*, PDF locator 63 (research planning).
- Apply: use neutral interview prompts about the last occurrence of the problem.
- Verify: findings contain observed past behavior and examples, not only opinions about a concept.

### P04 — Observe context, not just stated preference
Study the environment, tools, interruptions, collaborators and constraints in which a task occurs. Use observation or field visits when interviews alone cannot reveal behavior.

- Evidence: *Observing the User Experience*, PDF locators 229 and 258.
- Apply: capture context, workarounds, handoffs and breakdowns alongside the task flow.
- Verify: distinguish observed behavior from participant interpretation and researcher inference.

### P05 — Iterate usability testing throughout development
Treat evaluation as a repeated activity, not a final approval ceremony. Test meaningful tasks while changes are still inexpensive.

- Evidence: *Observing the User Experience*, PDF locator 290; *A Web for Everyone*, PDF locators 31 and 204.
- Apply: schedule formative checks after major flow and interaction changes.
- Verify: record task completion, errors, recovery, hesitation and assistance required.

## Interaction and information architecture

### P06 — Design around the user's mental model
Use familiar concepts and consistent relationships between labels, objects and actions. Introduce a new model only when it materially improves the task and can be learned.

- Evidence: *About Face*, PDF locator 50.
- Apply: document user terminology and map it to the product's data and controls.
- Verify: ask users to predict what a control or navigation item will do before activation.

### P07 — Make action possibilities and signifiers legible
A control should communicate that it is interactive and what action it supports. Do not rely on visual styling alone when labels, context or semantic roles are needed.

- Evidence: *About Face*, PDF locator 349; Donald Norman, *The Design of Everyday Things*, OCR locators 24 (affordance examples) and 196 (mapping).
- Apply: use explicit labels for ambiguous actions and semantic controls in implementation.
- Verify: users can identify interactive elements and predict their outcomes.

### P08 — Provide timely, meaningful feedback
Every consequential action needs a perceivable response: completion, progress, changed state, validation, failure or a next step. Feedback must reflect actual system state, not optimistic animation.

- Evidence: *About Face*, PDF locator 393; Donald Norman, *The Design of Everyday Things*, OCR locator 41 (feedback principle).
- Apply: specify feedback for save, submit, upload, navigation, background work and destructive actions.
- Verify: test delayed, failed and interrupted operations as well as the happy path.

### P09a — Prevent errors through constraints and recovery
Use sensible constraints to make invalid actions difficult, and provide recovery when mistakes still occur. Prefer clear, reversible actions over relying on users to remember hidden rules.

- Evidence: Donald Norman, *The Design of Everyday Things*, OCR locators 145 (designing for error) and 146 (forcing functions/physical constraints).
- Apply: constrain invalid inputs, validate early, preserve user work and offer undo or recovery where feasible.
- Verify: test common mistakes, boundary values, interruptions and recovery without data loss.

### P09 — Keep navigation compact and predictable
Make the structure easy to scan and avoid unnecessary hierarchy depth. Use familiar conventions where they reduce learning cost; deviations need a clear product reason.

- Evidence: *About Face*, PDF locator 605; *Don't Make Me Think, Revisited*, PDF locators 89 and 91.
- Apply: label destinations in user language and expose current location where needed.
- Verify: users can locate a target and explain where they are without trial-and-error.

### P10 — Design for scanning, not idealized reading
Use descriptive headings, clear grouping, concise labels and visual emphasis that reveals the page structure. Avoid making every item equally prominent.

- Evidence: *Don't Make Me Think, Revisited*, PDF locator 6; *Thinking with Type*, PDF locator 134.
- Apply: create a hierarchy of page title, section headings, primary action and supporting information.
- Verify: run a five-second comprehension check and a realistic find-the-information task.

### P11 — Preserve useful conventions
Conventions lower the amount users must learn. Change them only when the new behavior is clearly better and discoverable.

- Evidence: *Don't Make Me Think, Revisited*, PDF locator 91.
- Apply: keep common navigation, form and control behavior recognizable.
- Verify: check first-use discoverability and whether the custom pattern causes avoidable errors.

### P12 — Prefer early, small usability tests over no testing
A small formative test can expose obvious problems before the team invests in polish. It is directional evidence, not statistical proof.

- Evidence: *Don't Make Me Think, Revisited*, PDF locator 138.
- Apply: test one or a few representative users early, then repeat with broader coverage as risk requires.
- Verify: fix observed blockers and retest; do not report a tiny sample as population-wide validation.

## Visual design and typography

### P13 — Establish visual hierarchy deliberately
Use size, weight, contrast, position and spacing to express importance. Document structure and visual emphasis are related but not identical.

- Evidence: *Refactoring UI*, PDF locators 3 and 51; *Thinking with Type*, PDF locator 134.
- Apply: define a restrained hierarchy for headings, body, metadata, primary actions and secondary actions.
- Verify: inspect at realistic content density and ask users to identify the primary action.

### P14 — Choose a visual personality before decorating
Select a visual direction that supports the product's purpose, audience expectations and brand. Typography, color, density and surface treatment should reinforce the same direction.

- Evidence: *Refactoring UI*, PDF locator 18.
- Apply: write a one-sentence visual thesis and explicit anti-goals before selecting components.
- Verify: compare screens for consistency and ask whether the visual tone fits the product context.

### P15 — Use typography as information architecture
Type scale, weight, measure, line-height and spacing should clarify relationships and improve reading. Do not treat typography as a final cosmetic pass.

- Evidence: *Thinking with Type*, PDF locators 108 and 134; *The Elements of Typographic Style* (typographic craft reference; retrieve relevant passage per task).
- Apply: define semantic type roles and test actual font rendering, long text and language scripts.
- Verify: inspect line length, hierarchy, text zoom and readability on target devices.

### P16a — Prototype to resolve uncertainty before expensive implementation
Use low-cost prototypes to investigate uncertain flows and interaction models. A prototype is an experiment, not proof that the production system works.

- Evidence: *Designing User Interfaces*, PDF locator 23 (prototyping); *Lean UX*, EPUB section `OEBPS/ch10.xhtml` (hypotheses) and `OEBPS/ch03.xhtml` (outcomes, iteration and validation).
- Apply: state the hypothesis, prototype only what is needed to test it, and define a decision rule before the test.
- Verify: record participant behavior and revise the hypothesis; do not present prototype success as production validation.

### P16 — Use grids to create relationships, not rigidity
A grid can establish alignment, rhythm and repeatable composition. Break it only with intent and only when the result remains understandable and responsive.

- Evidence: *Grid Systems in Graphic Design*, PDF locator 9; *Making and Breaking the Grid*, EPUB sections `Thoughts on Structure: An Introduction` and `Using a Grid: Considerations and Best Practices`.
- Apply: specify columns, gutters, margins and responsive transformations rather than hard-coded desktop coordinates.
- Verify: inspect at intermediate widths and with content that expands beyond the ideal case.

### P17 — Control visual weight and contrast
Use contrast and emphasis to guide attention. Avoid weakening important text or controls through overly subtle color and weight choices.

- Evidence: *Refactoring UI*, PDF locator 51; *A Web for Everyone*, PDF locator 134.
- Apply: define semantic color roles and test every text/control state against contrast requirements.
- Verify: automated contrast checks plus visual inspection in each theme and state.

### P18a — Optimize typographic legibility, not stylistic novelty
Typography should support comfortable reading through suitable type size, spacing, measure and paragraph rhythm. Typeface character is secondary to comprehension when the two conflict.

- Evidence: *The Elements of Typographic Style*, PDF locators 24 (spacing), 31 (legibility) and 38 (paragraph structure).
- Apply: test body copy and dense information at actual display sizes, with actual fonts and scripts.
- Verify: inspect long-form content, narrow viewports, zoom and text scaling.

### P18 — Use imagery and depth only when they aid comprehension
Images, overlap and depth can establish grouping or focus, but decoration must not obscure content or interaction boundaries.

- Evidence: *Refactoring UI*, PDF locators 167 and 172.
- Apply: specify image purpose, crop, aspect ratio, loading behavior and accessible alternative.
- Verify: check missing-image, slow-network, narrow-screen and text-alternative states.

## Accessibility and inclusion

### P19 — Treat disability as an interaction between people and environments
Do not assume a single default user. Barriers can arise from the design, context, device or mismatch between task demands and user capabilities.

- Evidence: *A Web for Everyone*, PDF locator 22; *Inclusive Design for a Digital World*, PDF locator 21.
- Apply: include varied access needs during discovery and design review.
- Verify: involve people with relevant disabilities when feasible; do not infer their needs from a checklist alone.

### P20 — Make every critical function keyboard-operable
Keyboard access is a functional requirement, not an optional enhancement. Custom interactions need correct focus order, visible focus and predictable key behavior.

- Evidence: *A Web for Everyone*, PDF locator 249 (keyboard accessibility guidance); *Inclusive Design for a Digital World*, PDF locators 536 and 554.
- Apply: prefer native controls and test complete workflows without a pointer.
- Verify: keyboard-only task completion, focus visibility, escape behavior and focus restoration.

### P21 — Never use color as the only carrier of meaning
Color contrast and non-color cues are both necessary for perceivable information. Ensure text, controls, status and charts remain understandable in varied viewing conditions.

- Evidence: *A Web for Everyone*, PDF locator 134; *Inclusive Design for a Digital World*, PDF locator 554.
- Apply: pair color with labels, icons, patterns or text and test contrast in all states.
- Verify: contrast analysis plus grayscale/color-vision simulation as supplemental checks.

### P22 — Combine automated accessibility checks with manual evaluation
Automated scans catch some failures but cannot establish that a real task is accessible. Include keyboard, screen-reader, zoom and user testing in risk-appropriate validation.

- Evidence: *A Web for Everyone*, PDF locator 204; *Inclusive Design for a Digital World*, PDF locators 346 and 554.
- Apply: use automated checks early and manual testing before release.
- Verify: record assistive technology, browser, device, task and untested combinations.

## Content and experience design

### P23 — Treat interface language as part of the interaction
Labels, instructions, confirmations, empty states and errors determine whether people understand what happened and what to do next.

- Evidence: *Strategic Writing for UX* (retrieve the relevant chapter for voice, patterns and measurement); *Content Design*, EPUB section identifiers in the local index.
- Apply: write interface content alongside flows and component states.
- Verify: test comprehension and actionability with realistic users and translated content.

### P24 — Plain language is about comprehension, not just short words
A sentence can use simple vocabulary and still be confusing. Structure information around the user's question and the action they need to take.

- Evidence: *Content Design*, EPUB section `index_split_010.html` (plain language and user needs).
- Apply: lead with the answer/action, remove irrelevant detail and organize exceptions where users need them.
- Verify: ask users to explain the information and complete the associated task.

### P25 — Map experiences across stages and touchpoints
Use journey maps or service blueprints to reveal transitions, handoffs, dependencies and breakdowns that a single screen cannot show.

- Evidence: *Mapping Experiences*, EPUB section `OEBPS/me3e_ch03.xhtml` (journey mapping) and `OEBPS/me3e_ch04.xhtml` (service blueprint).
- Apply: map user actions alongside visible touchpoints and relevant backstage dependencies.
- Verify: validate stages and pain points with actual user evidence and operational stakeholders.

## Behavior and ethical choice architecture

### P26 — Review defaults for autonomy and informed choice
Defaults and friction influence decisions. Use them to reduce avoidable effort only when the default genuinely serves the user; do not hide alternatives or manipulate consent.

- Evidence: *Nudge*, PDF locators 177 and 200.
- Apply: document who benefits from each default and how users can change it.
- Verify: test comprehension, reversibility and the impact on different user groups.

## Frontend, systems and performance

### P27 — Make responsive layouts adapt to content and available space
Choose layout primitives according to the relationship between content and viewport/container size. Do not simply scale down a desktop composition.

- Evidence: *CSS: The Definitive Guide*, PDF locators 653 (Flexbox), 771 (Grid) and 1485 (container queries); *HTML & CSS QuickStart Guide*, EPUB section `Chapter 13: Going Mobile`.
- Apply: use fluid constraints, flexible tracks and deliberate component reflow.
- Verify: test narrow, intermediate and wide viewports with long content and real data.

### P28 — Keep component state and behavior explicit
Reusable components need clear inputs, state transitions and ownership. Avoid hidden state coupling that makes behavior unpredictable.

- Evidence: *Learning React*, PDF locators 117 (props), 253 (state) and 466 (components).
- Apply: define component contracts, controlled/uncontrolled behavior and loading/error/empty states.
- Verify: component tests cover state transitions and keyboard behavior; integration tests cover the user journey.

### P29 — Treat perceived performance as part of usability
Slow fonts, scripts and images can delay or destabilize the experience. Prioritize content visibility and meaningful progress over decorative loading.

- Evidence: *Web Performance in Action*, PDF locators 206 (font loading) and 371 (images).
- Apply: optimize critical assets, avoid invisible text while fonts load and reserve media dimensions.
- Verify: measure real build behavior under throttled networks and representative devices.

### P30 — Ensure the interface promise matches system behavior
A polished screen cannot compensate for incorrect, stale or unreliable data. Design explicit latency, failure, retry, consistency and recovery behavior around the actual system contract.

- Evidence: *Designing Data-Intensive Applications* is the architecture reference in this corpus; retrieve a topic-specific passage before applying a detailed reliability rule. This principle is a UDI synthesis, not a direct UI prescription from the book.
- Apply: document API guarantees, data freshness, error semantics and recovery before promising real-time or durable behavior.
- Verify: simulate failures, duplicate requests, stale data and partial completion.

### P31 — Use type systems to make invalid states harder to represent
Type-level modeling can help define stronger implementation contracts, but advanced Haskell concepts are not a direct UI design recipe or TypeScript reference.

- Evidence: Sandy Maguire, *Thinking with Types: Type-Level Programming in Haskell*; use only for deeper type-system concepts.
- Apply: model component variants and state constraints in the project's actual language and compiler.
- Verify: compile-time tests and runtime tests; check current language documentation.

## Coverage of all 24 local books

| Book | Where its discipline contributes | Principle references / boundary |
|---|---|---|
| Donald Norman, *The Design of Everyday Things* | Affordances, mapping, feedback, constraints and error recovery | P07–P09a; OCR-derived locators 24, 41, 145, 146 and 196 |
| Steve Krug, *Don't Make Me Think, Revisited* | Scanning, conventions, navigation and formative testing | P09–P12 |
| Alan Cooper et al., *About Face* | User goals, mental models, controls, feedback and navigation | P02, P06–P09 |
| Dario Calonaci, *Designing User Interfaces* | Interface design and prototyping | P16a; PDF locator 23 |
| Adam Wathan & Steve Schoger, *Refactoring UI* | Feature-first composition, hierarchy, personality, color and depth | P01, P13–P14, P17, P18 |
| Sarah Horton & Whitney Quesenbery, *A Web for Everyone* | Inclusive design, keyboard, contrast and iterative testing | P19–P22 |
| Regine M. Gilbert, *Inclusive Design for a Digital World* | Accessibility, assistive technology and mobile testing | P19–P22 |
| Elizabeth Goodman et al., *Observing the User Experience* | Research planning, field visits, interviews and usability testing | P03–P05 |
| Rob Fitzpatrick, *The Mom Test* | Non-leading customer discovery and evidence of past behavior | P03 |
| Jeff Gothelf & Josh Seiden, *Lean UX* | Hypotheses, outcomes, iteration and validation | P05, P16a |
| James Kalbach, *Mapping Experiences* | Journey maps, touchpoints and service blueprints | P25 |
| Richard Thaler & Cass Sunstein, *Nudge* | Defaults and choice architecture, with autonomy safeguards | P26 |
| Josef Müller-Brockmann, *Grid Systems in Graphic Design* | Alignment, proportions and typographic grids | P16 |
| Timothy Samara, *Making and Breaking the Grid* | Structured and expressive layout systems | P16 |
| Ellen Lupton, *Thinking with Type* | Typographic hierarchy, line spacing and measure | P10, P13, P15 |
| Robert Bringhurst, *The Elements of Typographic Style* | Legibility, spacing and paragraph rhythm | P18a |
| Jon Duckett, *HTML & CSS QuickStart Guide* | Frontend foundations and mobile layout | P27 |
| Eric Meyer & Estelle Weyl, *CSS: The Definitive Guide* | Flexbox, Grid and container-driven layout | P27 |
| Alex Banks & Eve Porcello, *Learning React* | Props, component boundaries and state | P28 |
| Sandy Maguire, *Thinking with Types* | Advanced Haskell type-system concepts | P31; not a visual-design or TypeScript guide |
| Martin Kleppmann, *Designing Data-Intensive Applications* | Data correctness and reliability constraints on UX promises | P30; retrieve a precise passage before detailed application |
| Jeremy Wagner, *Web Performance in Action* | Font and image loading and perceived speed | P29 |
| Sarah Richards / Kristina Halvorson, *Content Design* | User needs, content structure and plain language | P23–P24 |
| Torrey Podmajersky, *Strategic Writing for UX* | UX content, microcopy, voice and interface patterns | P23 |

## Limits and confidence

- These principles are a practical synthesis, not a systematic literature review or a formal meta-analysis.
- Source locators point to extracted PDF page indices or EPUB spine sections, not necessarily printed page numbers.
- Older technical books are useful for durable concepts; implementation details must be checked against current official documentation.
- The OCR-only Norman source needs visual verification before precise page-level citations are assigned.
- Some books in the corpus are specialized references, not UX books. Their use is deliberately bounded: DDIA informs system reliability, Thinking with Types informs type-system concepts, CSS/React books inform implementation, and grid/typography books inform visual craft.
- A rule is not automatically correct for every product. Context, user research, accessibility needs and measurable outcomes determine applicability.
