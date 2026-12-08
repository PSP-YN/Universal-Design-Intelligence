# Selected Figure Review — About Face, Chapters 1–16

**Review date:** 2026-12-06  
**Method:** Rendered 14 representative pages from the supplied PDF, reviewed them in a contact sheet, and inspected pages 49, 114, 156 and 163 at full resolution.  
**Scope:** Selected figure samples across Chapters 1–16. This is not a complete visual audit of those chapters or the book.

## Selected pages and findings

| PDF page | Printed page | Chapter / figure | Visual review |
|---:|---:|---|---|
| 49 | 19 | 1-4 — implementation, represented and mental models | The diagram clearly separates technology constraints, the designer-controlled represented model and the user's mental model. The central design implication is to make the represented model understandable; do not assume that a visually similar interface proves a correct mental model. Validate through observed task performance and user explanations. |
| 66 | 36 | 2-1/2-2 — research and Goal-Directed Design process | The process diagram links research activities and synthesis to design decisions. Treat it as a framework for sequencing and traceability, not a mandatory linear waterfall; research, design and validation often iterate. |
| 114 | 84 | 3-6 — mapping interview subjects to behavioral variables | The visual clusters interviewees across behavioral dimensions. The adjacent text explicitly says relative placement and recurring patterns matter more than false precision on an axis. Clusters are hypotheses for investigation, not proof of causal segments; triangulate with interview evidence and test whether behaviors cohere. |
| 156 | 126 | 5-2 — early interaction-framework sketch | The hand-drawn wireframe maps navigation, search/filter controls, result content and a map pane before visual styling. It demonstrates structural thinking and relationships. It is a historical web example; modern wireframes should also state responsive behavior, keyboard/focus flow, empty/error/loading states and semantic order. |
| 163 | 133 | 5-4 — visual-language studies | Four alternative visual treatments vary color, contrast and surface styling while holding a similar interaction structure. This supports exploring visual direction separately from interaction architecture, then bringing them together. Do not treat stakeholder preference as evidence of usability, accessibility or brand fit; test each direction against explicit experience attributes and constraints. |
| 207 | 177 | 7-1 — organizer/workspace pattern | The figure illustrates a list/index pane paired with a detail/content pane. The pattern is useful when users repeatedly move among related objects. Validate whether selection, preview, editing and navigation states remain clear on narrow screens and with keyboard/screen readers. |
| 243 | 213 | 9-1 to 9-3 — sovereign and transient postures | The examples contrast an application that owns the main work surface with transient utilities that appear briefly. The distinction is about task duration and context, not a requirement to imitate 2014 desktop chrome. Modern overlays/popovers must preserve focus, escape behavior and return context. |
| 284 | 254 | 11-2/11-3 — unnecessary interaction/dialog examples | The examples make the cost of irrelevant prompts visible. The principle is to avoid interrupting users for information that can be inferred safely or handled in context. This does not justify silent handling of sensitive or consequential choices; preserve explicit consent and confirmation where stakes require them. |
| 312 | 282 | 12-6/12-7 — error and confirmation dialogs | The examples show vague, unhelpful error copy and a confirmation that does not explain consequences well. The source's criticism is sound: messages should identify the issue, explain impact and provide recovery. A confirmation is useful only when it communicates a meaningful consequence and gives a real choice. |
| 322 | 292 | 12-14/12-15 — spatial and logical control mapping | The stove diagrams show how physical placement can map controls to burners, and how poor logical grouping can create ambiguity. Mapping should be tested with real users and physical context; do not assume proximity alone resolves all ambiguity, especially where controls are visually similar or safety-critical. |
| 346 | 316 | 13-6 — gesture-based photo editing | The photo editor uses direct manipulation and visible control points over an image. This is appropriate for spatial adjustments, but gesture-only operation excludes some users and is difficult to discover. Provide explicit controls, keyboard/assistive alternatives and numeric precision where the task requires it. |
| 363 | 333 | 14-2/14-3 — save changes and Save As | The page illustrates the mismatch between a user's “save” goal and dialogs that mix naming, location and overwrite concerns. The redesign principle is to organize file actions around user intent and reveal only relevant choices. Current file pickers and overwrite prompts must still communicate destination, identity and irreversible consequences accurately. |
| 400 | 370 | 15-4 — multiple undo/redo | The figure shows a history-oriented undo/redo model rather than a single isolated reversal. The principle is to make action history and recovery understandable. Undo is not a substitute for explicit approval when an operation has external effects, cannot be fully reversed or affects other people. |
| 416 | 386 | 16-3 — guided tour | The tour overlays a sequence of features and short explanations. It can orient users when features are not self-evident, but tours are easy to skip, forget or make stale. Prefer contextual progressive disclosure, skippable/replayable guidance and immediate task completion over mandatory feature tours. |

## Cross-figure conclusions

1. **Mental-model fit must be tested, not inferred from visual similarity.** Represented models, navigation structures and control mappings are hypotheses until validated through user behavior and comprehension.
2. **Research diagrams are not causal evidence.** Behavioral clusters can guide persona hypotheses but do not establish causal segments or population prevalence.
3. **Separate interaction structure from visual direction, then validate both together.** Visual alternatives can make experience attributes discussable; stakeholder preference alone does not establish usability or accessibility.
4. **Dialogs and interruptions require consequence-based design.** Remove low-value prompts, but retain explicit authorization for sensitive or high-impact actions.
5. **Gestures and undo need complementary safeguards.** Direct manipulation should have alternatives; undo cannot guarantee recovery from external or irreversible effects.
6. **Historical examples require translation.** Screenshots from the 2013–2014 product landscape are not current interface specifications.
7. **Accessibility is not visible in screenshots alone.** Keyboard support, focus order, semantics, screen-reader announcements, zoom/reflow, target size and motion behavior require separate testing.

## Coverage limitations

- Fourteen pages across Chapters 1–16 were inspected in a contact sheet; only pages 49, 114, 156 and 163 received separate full-resolution inspection in this batch.
- The sample intentionally covers research/process, mental models, visual language, desktop patterns, dialogs, mapping, gestures, file workflows, undo and help. It does not inspect every figure or every chapter subsection.
- This is not a complete accessibility audit or owner/editor acceptance. The review manifest remains unchanged; no human `figure_review` or `claim_review` state is implied.

## Next actions

1. Inspect additional high-risk figures from Chapters 7–16 where controls, data storage, undo, gesture and error recovery examples are central.
2. Compare claims with current platform and accessibility standards before turning historical examples into implementation rules.
3. Have the owner/editor review the report and record any accepted corrections in the manifest.
