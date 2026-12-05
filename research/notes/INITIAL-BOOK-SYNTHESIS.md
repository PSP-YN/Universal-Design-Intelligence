# Initial Book Synthesis — Software / UX Foundation

Status: first synthesis from extracted text and inspected contents. This is not a claim that all 24 books have been read cover-to-cover. Full chapter-by-chapter review and page-specific evidence notes remain in progress.

## Cross-source principles

### Start from user goals, not screen decoration
Interaction design and usability sources converge on understanding what people are trying to accomplish before choosing controls, navigation or layout. Translate the goal into a task and a measurable success state.
Operational rule: write the user task in one sentence, then sketch the shortest comprehensible flow. Add steps only when they reduce confusion, risk or effort.

### Make the interface understandable at a glance
Web usability material emphasizes scanning, clear signposting, recognizable navigation and reducing unnecessary cognitive work. Users often scan rather than read every word.
Operational rule: use descriptive headings, clear labels, visible hierarchy, recognizable conventions and concise copy. Test whether a first-time user can identify the page purpose and next action quickly.

### Visual hierarchy is a system, not decoration
The inspected Refactoring UI contents cover hierarchy, emphasis, spacing systems, typography, color, labels and choosing a visual personality. These are connected decisions.
Operational rule: establish a deliberate type scale, spacing scale, color roles and emphasis levels. Use contrast and placement to communicate importance; do not make every element visually loud.

### Design content and interaction together
Strategic Writing for UX contents cover organizational/user goals, voice, content-first design, interface text patterns, editing and measurement. Content is part of product behavior.
Operational rule: write button labels, field instructions, empty states, confirmations and errors as part of interaction design. Each message should tell the user what happened and what to do next.

### Accessibility is a product quality attribute
Accessibility sources and WCAG require interfaces to be perceivable, operable, understandable and robust. Automated checks alone cannot establish conformance.
Operational rule: use semantic HTML, keyboard access, visible focus, accessible names, proper form labels, sufficient contrast, captions and manual assistive-technology checks.

### Validate with people and observable behavior
Usability testing and research methods matter because team opinions are not evidence of user success.
Operational rule: test representative users performing realistic tasks. Record task completion, errors, time, points of hesitation and qualitative feedback. Make small, testable improvements.

### Optimize performance as part of experience
Frontend performance affects whether people can reach and use the product. Performance engineering must be measured on real builds and representative devices/networks.
Operational rule: set budgets, optimize critical rendering and media, avoid unnecessary JavaScript, and inspect field data where available. Record test conditions.

### Growth starts with customer truth
Customer-discovery material cautions against leading questions and compliments as evidence. Product teams need examples of past behavior, current workarounds and real commitments.
Operational rule: ask about the last time a person faced the problem, what they did, what it cost and what alternatives they tried. Do not ask whether they would hypothetically use an idea and treat agreement as validation.

## Source-specific extraction queue
- Don Norman: scanned/image-only PDF; OCR required before page-level synthesis.
- Steve Krug: contents reviewed; chapter notes to extract for scanning, navigation, mobile, accessibility and usability testing.
- Refactoring UI: contents extracted; convert visual hierarchy, spacing, type, color and component guidance into implementation rules.
- About Face: extract goal-directed interaction design, personas, mental models, controls and feedback.
- A Web for Everyone / Inclusive Design for a Digital World: extract accessibility and inclusive research practices, then cross-check against WCAG 2.2.
- CSS: The Definitive Guide / Learning React / Thinking with Types (Haskell): extract advanced type-system concepts selectively; do not treat it as a UI/visual or TypeScript reference.
- Web Performance in Action: extract measurement and optimization concepts, then verify current browser metrics.
- Strategic Writing for UX / Content Design: extract voice, labels, error/empty states, content quality and measurement.
- Lean UX / Mapping Experiences / Observing the User Experience / The Mom Test: extract discovery, research, journey mapping and hypothesis testing.
- Typography and grid books: extract composition principles and test against responsive interfaces.

## Important caution
Books are not a substitute for current platform specifications. Older examples may be visually or technically outdated. Preserve principles, verify current implementations, and document edition/date.
