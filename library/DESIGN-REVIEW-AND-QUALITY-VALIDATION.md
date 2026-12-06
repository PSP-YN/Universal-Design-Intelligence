# Design Review and Quality Validation — Playbook

**Type:** Operational evaluation framework  
**Scope:** Product flows, websites, apps, content-heavy experiences, dashboards and digital communication  
**Purpose:** Replace subjective “looks good” approval with traceable evidence about usability, visual quality, accessibility, responsive behavior and reliability.

## 1. Define the review before looking at the pixels

Record:
- artifact and version under review;
- intended audience and user context;
- primary tasks and success criteria;
- supported platforms, viewports, languages and input methods;
- known constraints and risks;
- evidence already available;
- review owner and decision deadline.

A review without a task model becomes a list of personal preferences.

## 2. Review in layers

### Layer A — Purpose and content
- Is the audience clear?
- Does the artifact solve the stated task?
- Is the value or purpose understandable?
- Is the content accurate, current and appropriately scoped?
- Are claims supported and limitations visible?

### Layer B — Information architecture and flow
- Can users predict where to go?
- Are labels and navigation understandable?
- Is the sequence aligned to the task?
- Are decisions and consequences clear?
- Can users undo, edit, cancel or recover?

### Layer C — Interaction behavior
- Are all controls identifiable and operable?
- Are hover, focus, active, selected, disabled, loading, success, empty and error states defined where relevant?
- Does the system communicate what happened?
- Are destructive and irreversible actions protected proportionately?
- Are keyboard and touch interactions coherent?

### Layer D — Visual design
- Is hierarchy intentional and consistent?
- Are alignment, spacing, typography and contrast coherent?
- Does color communicate meaning without carrying meaning alone?
- Do imagery and illustration support the content?
- Is decoration subordinate to the task?

### Layer E — Accessibility and inclusion
- Semantic structure and accessible names;
- keyboard operation and visible focus;
- contrast and non-color cues;
- zoom, text scaling and reflow;
- captions/transcripts and alternatives for media;
- reduced-motion behavior;
- localization, script coverage and assistive-technology behavior.

### Layer F — Responsive and technical quality
- target viewport behavior and overflow;
- loading and perceived performance;
- offline, timeout and partial failure behavior;
- browser/device compatibility;
- data privacy and security boundaries;
- runtime errors and broken links.

## 3. Use the right evidence

| Question | Useful evidence | What it cannot prove alone |
|---|---|---|
| Can users find a destination? | Tree test, first-click test, task observation | Overall satisfaction or long-term retention |
| Can users complete a task? | Moderated/unmoderated usability test | Population-wide success from a small sample |
| Is the interface accessible? | Automated rules, keyboard review, screen reader and user testing | Full conformance from an automated score |
| Does the layout adapt? | Real viewport/device inspection, zoom and text scaling | All devices from a few emulator widths |
| Is performance acceptable? | Lab profiling and field metrics | Real-user experience from a single synthetic run |
| Is content clear? | Comprehension tasks, support-query analysis, content review | User understanding from stakeholder approval |
| Is a change better? | Predefined comparative task evaluation or controlled experiment | Causality from uncontrolled before/after metrics |

Use quantitative measures when the question supports measurement. Use qualitative observation to understand why. Keep sample size, recruitment and confidence limitations visible.

## 4. Severity model

Prioritize by user impact, frequency, reach and reversibility—not by how visually irritating an issue feels to the reviewer.

- **Critical:** blocks a core task, creates a serious safety/privacy/security risk, or causes irreversible unintended harm.
- **High:** prevents a common task for a meaningful user group, causes data loss, or makes recovery impractical.
- **Moderate:** creates repeated confusion, avoidable errors or substantial friction, but a workaround exists.
- **Low:** cosmetic inconsistency or minor friction with limited task impact.

Record affected users, reproduction steps, expected behavior, actual behavior, evidence and proposed resolution. Do not inflate severity to win a design preference dispute.

## 5. Review protocol

1. Read the brief and task model.
2. Inspect the artifact without relying on implementation assumptions.
3. Complete representative tasks using keyboard and pointer/touch.
4. Test empty, long, invalid, loading, error and success data.
5. Inspect narrow, intermediate and wide viewports; test zoom and text scaling.
6. Review content, labels, contrast, focus and semantics.
7. Run automated checks as supporting evidence.
8. Record findings with severity and reproducible evidence.
9. Fix high-impact problems before polishing low-impact details.
10. Re-test the changed flow and adjacent states.
11. Record unresolved risks and obtain explicit acceptance where appropriate.

## 6. Finding template

For each issue, record:

- **ID / title:**
- **Location / state:**
- **User task affected:**
- **Expected behavior:**
- **Observed behavior:**
- **Evidence:** screenshot, recording, test result, source or user observation
- **Severity and rationale:**
- **Affected viewport/input/language:**
- **Recommended change:**
- **Retest criteria:**
- **Status / owner:**

Avoid vague findings such as “make it more modern”, “improve UX” or “looks off”. State the observable issue and user consequence.

## 7. Exit criteria

A review can be closed when:
- critical and high-severity findings are fixed or explicitly accepted by the accountable owner;
- core tasks have been re-tested;
- known accessibility and responsive gaps are documented;
- visual changes have been inspected in rendered output;
- no unsupported claims are introduced;
- remaining risks, test scope and evidence are recorded.

“Passed automated tests” is not equivalent to “accessible”, “usable” or “production-ready”. State exactly what was tested and what remains untested.

## 8. Source trail

- [Editorial quality standard](EDITORIAL-QUALITY-STANDARD.md)
- [Interaction states and recovery](../research/notes/INTERACTION-STATE-AND-RECOVERY-PATTERNS.md)
- [Visual hierarchy and layout](VISUAL-HIERARCHY-AND-LAYOUT.md)
- [Information architecture and navigation](INFORMATION-ARCHITECTURE-AND-NAVIGATION.md)
- [Form design and validation](FORM-DESIGN-AND-VALIDATION.md)
- [24-book coverage index](../research/notes/CHAPTER-SYNTHESIS-COVERAGE.md)
- [Current accessibility and frontend cross-checks](../research/notes/RESEARCH-ADDENDUM-ACCESSIBILITY-CONTENT-GRID-PERFORMANCE.md)

Use this playbook as a repeatable review protocol. It is not a certification scheme and does not replace specialist audits or representative user research.
