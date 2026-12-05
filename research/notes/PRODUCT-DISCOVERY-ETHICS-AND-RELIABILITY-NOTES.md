# Product Discovery, Choice Architecture and Reliability — Evidence Notes

Review status: targeted retrieval from the private corpus. PDF locators are extracted page indices, not guaranteed printed page numbers. These notes are selected paraphrases, not exhaustive chapter reviews.

## Designing User Interfaces — bibliographic metadata pending
- PDF locator 32: interfaces should provide continuous feedback to the user.
- PDF locator 231: signs and interface cues act as feedback and may themselves require interpretation.
- PDF locator 289: usability is associated with consistency, error prevention, familiarity, feedback, navigation and visual clarity.
- PDF locator 291: accessibility is described as necessary to make usability available to all users.
- PDF locator 401: navigation patterns can provide orientation and current-position cues.
- Derived practice: use familiar patterns when they reduce learning cost; provide continuous, relevant feedback; preserve orientation; prevent predictable errors; treat accessibility as a core usability requirement.
- Validation: observe whether users understand current location and system state; test navigation, error prevention and keyboard operation. Verify bibliographic details before using formal citations.

## The Mom Test — Rob Fitzpatrick
- PDF locator 56: learning about customers and their problems is approached through focused conversations.
- PDF locators 54 and 71: pre-planned learning questions and questions grounded in real customer behavior are emphasized.
- PDF locator 116: choose a focused, findable segment and agree on a small set of learning goals.
- PDF locator 98: customer learning should be shared rather than remaining in one person's head.
- Derived practice: ask about recent concrete behavior and existing workarounds rather than hypothetical enthusiasm; avoid pitching during discovery; record evidence and share learning across the team.
- Validation: review interview questions for leading language; distinguish observed past behavior from speculative future intent; document participant segment and limitations.

## Nudge — Richard H. Thaler and Cass R. Sunstein
- PDF locators 114 and 130: choice architecture is unavoidable; the framing and arrangement of options influence decisions.
- PDF locators 132 and 294: incentives and choice arrangements are discussed as factors affecting decisions.
- Derived practice: recognize that defaults, ordering and framing influence behavior; make consequential choices understandable; preserve meaningful user agency; disclose defaults and provide a clear way to change them.
- Ethical boundary: do not use choice architecture to trick, coerce, hide costs, manufacture urgency or make cancellation harder. Evaluate whether the design benefits the user, not only the product metric.
- Validation: test comprehension of defaults and consequences; compare opt-in/opt-out outcomes; review reversibility and symmetry of actions.

## Designing Data-Intensive Applications — Martin Kleppmann
- PDF locator 32: quick recovery from human errors is identified as a reliability concern.
- PDF locator 390: correctness and fault tolerance are connected to consistency and consensus behavior.
- PDF locator 551: consistency guarantees are discussed in the context of data systems.
- Derived practice: interface reliability depends on truthful system state, data integrity and recoverability; design explicit pending/success/failure states; do not show an action as complete before the underlying operation is confirmed.
- Scope boundary: this is a data-systems source, not a visual design manual. Apply it to product state, synchronization, persistence, recovery and correctness—not typography or visual style.

## Thinking with Types — Sandy Maguire
- This source is about Haskell type-level programming, constraints and GADTs (for example, PDF locators 9, 34, 66 and 130); it is not Ellen Lupton's typography book.
- Design relevance is indirect: advanced type systems can encode invariants and make invalid states harder to represent in software.
- Do not retrieve this source for typography, visual hierarchy or interface-writing decisions. Use it only when a project explicitly involves Haskell/type-level programming or when discussing type-level modeling with a clear language boundary.

## Cross-source application
- Product discovery should establish user problems and evidence before interface solutions are selected.
- Every interface arrangement influences user choices; defaults and friction must be evaluated ethically.
- Reliable UI must reflect confirmed system state and support recovery from errors.
- Separate product-design evidence from specialist engineering references; relevance depends on the decision being made.
