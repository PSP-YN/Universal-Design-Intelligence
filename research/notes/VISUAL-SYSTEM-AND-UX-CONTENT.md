# Visual Systems and UX Content — Evidence Notes

Status: initial synthesis from extracted contents and targeted passages. Page references are printed book page numbers where shown in the contents, not PDF viewer page numbers.

## Refactoring UI — Adam Wathan and Steve Schoger
The contents organize practical visual craft into: starting from a feature, visual hierarchy, layout and spacing, text, color, depth, images and finishing touches.

### Derived rules
- Begin with a real feature or content sample, not an abstract empty layout. This exposes actual density, hierarchy and states.
- Decide the visual personality early, then constrain choices so the interface remains coherent.
- Establish hierarchy through relative emphasis, contrast, placement and scale. Do not make every element equally prominent.
- Use spacing intentionally to communicate grouping and separation. Establish a spacing/sizing scale, but do not force every gap into a rigid grid.
- Create a type scale; control line length, line height, alignment and letter spacing for readability.
- Build color shades and semantic roles in advance. Test contrast and never communicate status through color alone.
- Use depth, shadows and overlap only when they communicate elevation or grouping.
- Choose images for the actual size and context; maintain readable text contrast over imagery.

### Useful chapter references
- Visual hierarchy: book pp. 29–52
- Layout and spacing: pp. 55–83
- Designing text: pp. 87–115
- Working with color: pp. 118–146
- Creating depth: pp. 149–170
- Working with images: pp. 173–187
- Finishing touches begins p. 191

### UDI implementation
Create tokens for semantic color roles, typography, spacing, radii, elevation and motion. Keep primitive values separate from semantic aliases. Components consume semantic tokens, not arbitrary one-off values. Each product may define its own brand palette and visual personality.

## Strategic Writing for UX — Torrey Podmajersky (2019)
The contents emphasize aligning people and organizational goals, voice, content-first design, interface text patterns, editing and measuring content effectiveness.

### Derived rules
- Treat words as part of the interaction model, not decoration added after UI design.
- Button and link labels should describe the action or destination.
- Empty states should explain why the view is empty and give a useful next step.
- Form labels and instructions should be explicit; placeholder text is not a substitute for a label.
- Confirmation and notification copy should clarify what happened and whether further action is needed.
- Error messages should explain the problem in user-understandable terms and offer a recovery path.
- Define product voice as a repeatable decision tool, not just adjectives in a brand guide.
- Evaluate content by whether people understand and complete the task, not by whether stakeholders like the wording.

### Useful chapter references
- Content goals: pp. 1–14
- Voice: pp. 15–35
- Content-first design: pp. 37–45
- UX text patterns: pp. 47–91
  - Buttons and links: pp. 53 onward
  - Empty states: pp. 62–65
  - Form labels and controls: pp. 65–73
  - Confirmation, notifications and errors: pp. 80–91
- Measuring UX content effectiveness: pp. 103–134
- Tooling and content workflow: pp. 137–148

## Cross-source UDI rules
1. Visual hierarchy and content hierarchy must reinforce each other.
2. Use a coherent design system, but tailor visual direction to the product and audience.
3. Use real content and real data states early; placeholder-only mockups hide design problems.
4. Every action needs a clear label and predictable result.
5. Empty, loading, error, success and permission states are first-class design states.
6. Tokens create consistency; they do not replace design judgment.
7. Accessibility constraints should inform palette, typography, layout and interaction from the beginning.

## Evidence boundaries
This note is a concise original synthesis from the source contents and selected material. It is not a substitute for reading the full chapters. Verify color contrast, typography rendering, component behavior and accessibility using current standards and tests.
