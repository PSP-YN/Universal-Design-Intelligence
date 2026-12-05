# Book-to-Domain Map — UDI Personal Research Corpus

This map routes relevant sources into design work. It is not a claim that every book is a UI/UX textbook or that every chapter has been fully synthesized. The local source files, extracted text and SQLite index are private research inputs and are excluded from Git.

| Source | Strongest UDI use | How to apply | Boundary / caution |
|---|---|---|---|
| Don Norman, *The Design of Everyday Things* | Interaction design, affordances, signifiers, mapping, feedback, constraints, mental models, error | Check whether users can predict actions and understand system state | Older examples; preserve principles, verify modern patterns |
| Steve Krug, *Don't Make Me Think, Revisited* | Web usability, scanning, navigation, first-use comprehension, lightweight testing | Evaluate whether page purpose and next action are obvious | Do not treat a short test as statistical proof |
| Alan Cooper et al., *About Face* | Goal-directed interaction, personas, mental models, controls, feedback, visual hierarchy | Design around user goals and coherent interaction models | Adapt methods to project scale and current platforms |
| Jenifer Tidwell et al., *Designing User Interfaces* | Interaction patterns and interface pattern trade-offs | Use as a pattern reference, compare fit and consequences | Patterns are contextual, not prescriptions |
| Adam Wathan & Steve Schoger, *Refactoring UI* | Visual hierarchy, spacing, typography, color, depth, imagery | Improve real screens using hierarchy and visual weight | Practitioner guidance; test with users and accessibility criteria |
| Sarah Horton & Whitney Quesenbery, *A Web for Everyone* | Inclusive web design, universal usability, content and accessibility | Include diverse users and access needs from discovery onward | Cross-check requirements against current WCAG and local law |
| Regine M. Gilbert, *Inclusive Design for a Digital World* | Disability inclusion, inclusive process, accessibility practices | Review barriers in context and include disabled users | Do not reduce accessibility to a checklist |
| Mike Kuniavsky, *Observing the User Experience* | Field research, observation, interviews, usability methods | Choose methods based on the uncertainty being investigated | Research ethics, consent and sampling matter |
| Rob Fitzpatrick, *The Mom Test* | Customer discovery and interview quality | Ask about real past behavior, workarounds and costs | Not a substitute for usability testing or market sizing |
| Jeff Gothelf & Josh Seiden, *Lean UX* | Hypotheses, iterative delivery, collaborative validation | Make assumptions testable and shorten feedback loops | Do not use speed as an excuse to skip research |
| James Kalbach, *Mapping Experiences* | Journey maps, experience maps, service blueprints, alignment | Visualize stages, actors, touchpoints and pain points | Maps must be evidence-based, not decorative artifacts |
| Richard Thaler & Cass Sunstein, *Nudge* | Choice architecture and behavioral design | Examine defaults, friction and decision environments ethically | Guard against manipulation; protect autonomy and informed choice |
| Josef Müller-Brockmann, *Grid Systems in Graphic Design* | Grid, alignment, composition and visual rhythm | Create structure and consistency across layouts | Break the grid deliberately when communication benefits |
| Timothy Samara, *Making and Breaking the Grid* | Editorial composition, grid systems and expressive layout | Explore structured and intentionally broken compositions | Print/editorial examples need responsive translation |
| Ellen Lupton, *Thinking with Type* | Typography, hierarchy, text as visual communication | Establish typographic roles and readable hierarchy | Test actual fonts, scripts, sizes and rendering |
| Robert Bringhurst, *The Elements of Typographic Style* | Detailed typographic craft and editorial quality | Refine measure, spacing, rhythm and type pairing | Print-centric conventions may not map directly to screens |
| Jon Duckett, *HTML and CSS QuickStart Guide* | Web foundations and introductory structure/styling | Useful for basic mental models and onboarding | Verify syntax and current practices against MDN/specs |
| Eric Meyer & Estelle Weyl, *CSS: The Definitive Guide* | CSS layout, cascade, responsive styling and implementation | Understand layout behavior and browser rendering | Edition may predate modern CSS; check current browser support |
| Alex Banks & Eve Porcello, *Learning React* | React component and state concepts | Inform component architecture and implementation | Verify current APIs against official React documentation |
| Sandy Maguire, *Thinking with Types: Type-Level Programming in Haskell* | Advanced type systems, type-level modeling, generics and compile-time representation of constraints | Use selectively for deeper software modeling and type-system concepts; it is not a practical UI component guide | Not a visual/UX source or a TypeScript book; examples use Haskell/GHC concepts |
| Martin Kleppmann, *Designing Data-Intensive Applications* | Product architecture, data correctness, reliability and system trade-offs | Ensure UX promises match data and system behavior | Not a UI/visual design source |
| Jeremy Wagner, *Web Performance in Action* | Performance fundamentals and user-perceived speed | Connect implementation choices to perceived experience | Metrics and browser APIs have evolved; use current web.dev guidance |
| Sarah Richards, *Content Design* | Content strategy, user-centered information and plain language | Design information around user questions and comprehension | Validate content with real tasks and audience language |
| Torrey Podmajersky, *Strategic Writing for UX* | Voice, interface copy, labels, errors, empty states and content measurement | Treat words as interaction design and test their effectiveness | Adapt examples to product tone, localization and accessibility |

## Retrieval policy

- Use topic-specific retrieval rather than injecting every book into every prompt.
- For product discovery: Kuniavsky, The Mom Test, Lean UX, Mapping Experiences, About Face.
- For interaction: Norman, About Face, Krug, Designing User Interfaces.
- For visual craft: Refactoring UI, Müller-Brockmann, Samara, Lupton, Bringhurst.
- For accessibility: A Web for Everyone, Inclusive Design for a Digital World, plus current W3C/WCAG/ARIA guidance.
- For content: Content Design, Strategic Writing for UX, Krug.
- For frontend: CSS: The Definitive Guide, HTML/CSS QuickStart, Learning React, Web Performance in Action.
- For system correctness and implementation contracts: Designing Data-Intensive Applications, Thinking with Types (Haskell type-system concepts) and current architecture/security documentation.
- For behavior: Nudge, used critically and ethically.

A book may contribute to multiple domains. Preserve source and locator when a retrieved principle informs a design decision. Do not reproduce substantial copyrighted passages; use short excerpts, original synthesis and references.


## Selected chapter-note index

These notes add source-located synthesis for sources that previously appeared mainly in the domain map or operational-principles catalogue:

- User research and field observation: USER-RESEARCH-METHODS-CHAPTER-NOTES.md — Observing the User Experience.
- Interface patterns and prototyping: INTERFACE-PATTERNS-AND-PROTOTYPING-CHAPTER-NOTES.md — Designing User Interfaces.
- Frontend foundations: FRONTEND-FOUNDATIONS-CHAPTER-NOTES.md — CSS: The Definitive Guide, Learning React and HTML & CSS QuickStart Guide.

These are selected chapter-level notes, not exhaustive chapter-by-chapter coverage. Preserve PDF page-index and EPUB section-locator caveats, and verify changing technical details against current standards and official documentation.

For an explicit source-by-source index, see CHAPTER-SYNTHESIS-COVERAGE.md. It distinguishes selected synthesis from exhaustive chapter-by-chapter coverage.
