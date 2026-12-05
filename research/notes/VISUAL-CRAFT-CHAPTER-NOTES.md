# Visual Craft — Source-Specific Evidence Notes

Review status: targeted retrieval and synthesis from the private local corpus. PDF locators below are extracted PDF page indices, not guaranteed printed page numbers. These notes paraphrase selected material; they are not exhaustive chapter summaries.

## Refactoring UI — Adam Wathan and Steve Schoger

### Evidence reviewed
- PDF locator 11: early visual decisions should be made with broad structural hierarchy before polishing detail; grayscale work is used to reason about spacing, contrast and size without color carrying the hierarchy.
- PDF locator 37: hierarchy can be improved by reducing the contrast of secondary text relative to its background rather than relying on indiscriminate grey text.
- PDF locators 48–53: contrast should encode action priority; primary, secondary and tertiary actions need visibly differentiated emphasis.
- PDF locator 115: letter spacing is a deliberate typographic variable, not a substitute for correcting size, weight or typeface choices.
- PDF locator 143: color contrast has to be checked against readability requirements; a palette decision can create hierarchy and legibility problems.
- PDF locator 160: shadow/elevation should be treated as a system alongside color, typography, spacing and sizing.
- PDF locator 198: surface decoration is a later layer; decoration cannot compensate for weak hierarchy, spacing or typography.

### Derived practice
1. Establish hierarchy using size, weight, spacing and grouping before adding decorative color or imagery.
2. Define action tiers and apply them consistently; do not style every action as primary.
3. Treat elevation, radii, spacing and type scales as tokens rather than isolated one-off values.
4. Validate contrast on actual foreground/background pairs, including muted and disabled states; visual subtlety does not excuse unreadable text.
5. Review the page in grayscale to expose hierarchy that depends too heavily on hue.

### Validation
- Capture the same page in grayscale and check whether primary task, section structure and secondary information remain distinguishable.
- Audit every semantic text/action/status pair against the required contrast threshold.
- Compare component states side by side for consistent spacing, elevation and action priority.

## Thinking with Type — Ellen Lupton

### Evidence reviewed
- PDF locator 42: typographic scale and contrast can establish hierarchy; changing scale is one of several ways to differentiate levels.
- PDF locator 108: leading/line spacing is a core part of typographic texture and readability.
- PDF locator 112: line length and measure affect readability; centered text should not be used indiscriminately for long passages.
- PDF locator 132: a type family with a useful range of weights/styles supports a coherent hierarchy.
- PDF locator 144: hierarchy can be expressed through coordinated changes in size, weight, leading, style and column structure.
- PDF locator 198: baseline rhythm can be coordinated with a spacing increment to create consistent vertical structure.

### Derived practice
1. Define a limited type scale with meaningful semantic roles; avoid arbitrary font-size drift.
2. Tune line length and line spacing for the actual content and viewport, not just the design canvas.
3. Use type family/weight/size/leading and column structure as a coordinated system.
4. Reserve centered alignment for short, intentionally composed text; use readable measure for long-form content.
5. Test the hierarchy with real content lengths, including long headings, mixed case and localization.

### Validation
- Inspect at narrow and wide viewports with realistic content, not placeholder-only copy.
- Check body measure, line-height, heading wrap and hierarchy consistency.
- Verify the type scale in both themes and at browser zoom.

## Grid Systems in Graphic Design — Josef Müller-Brockmann

### Evidence reviewed
- PDF locator 15: a grid provides a structural field for aligning typography, imagery and other design elements.
- PDF locators 79 and 89: examples show content regions and image/text spans organized against grid fields.
- PDF locator 122: precise alignment contributes to a coherent composition.
- PDF locator 152: the grid is used to coordinate different visual elements in a composed environment.

### Derived practice
1. Use a grid to establish relationships and alignment, not to force every content block into identical shapes.
2. Define columns, gutters, margins and vertical rhythm according to content and target viewport.
3. Let content importance determine span and grouping; preserve clear alignment across sections.
4. Adapt the grid responsively rather than shrinking a desktop grid until it breaks.

### Validation
- Overlay column and baseline guides on representative desktop and mobile screens.
- Check alignment across headers, content, cards, tables and footer.
- Test long labels, translated text and variable content density.

## Scope and caveats

- The cited locators are source-extraction indices; verify against the original page image before treating them as printed page references.
- The notes capture selected high-relevance passages, not every chapter or all arguments in these books.
- Historical graphic-design principles need adaptation to interactive, responsive and accessible interfaces.
- These books do not replace WCAG, current platform guidance, browser specifications or user research.
