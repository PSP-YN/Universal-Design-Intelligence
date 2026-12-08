# Refactoring UI — Selected Chapter-Level Evidence

Review status: targeted retrieval from the supplied PDF, not an exhaustive review. Authors Adam Wathan and Steve Schoger are confirmed from the source; publication/edition metadata is not available in the extracted front matter. PDF locators below are extracted page indices and may differ from printed page numbers.

## Start from the problem and the content
- PDF locator 8, “Start with a feature, not a layout”: the source argues for beginning with a concrete feature rather than designing an empty application shell.
- PDF locator 9: the chapter develops the same feature-first direction.
- PDF locator 67: for responsive applications, the source suggests starting with a narrow, mobile-first canvas.

**Application**
- Design around a real user task, representative content and the smallest complete workflow before adding a generic dashboard shell.
- Use realistic data and content density before locking component dimensions.
- Start narrow when the product's primary use is mobile or when narrow constraints expose hierarchy and content problems early; do not treat a fixed 400px canvas as a universal responsive rule.

**Validation**
- Can a user complete the main task with the minimum required interface?
- Does the layout remain coherent at narrow widths before desktop expansion?
- Are secondary panels and controls justified by a real task?

## Visual hierarchy and emphasis
- PDF locator 30: visual hierarchy is described as the relative perceived importance of interface elements.
- PDF locator 39, “Emphasize by de-emphasizing”: reducing competing emphasis can make the primary element more apparent.
- PDF locator 42: information can be presented in a more directly scannable form rather than relying on verbose labels.
- PDF locator 66: width restraint also applies within individual sections; a full-width navigation bar does not imply every section must be full-width.

**Application**
- Establish a clear primary action and one dominant information priority per view or section.
- De-emphasize secondary controls and metadata before adding more accent colors, shadows or larger headings.
- Use concise, scannable labels where the data itself can carry the meaning, but preserve accessible names and necessary context.
- Do not make every card, metric and action equally prominent.

**Validation**
- Review a grayscale or low-detail screenshot: does the intended reading order remain clear?
- Ask a reviewer to identify the primary action and most important information within a few seconds.
- Check that status and action meaning is not communicated by color alone.

## Layout, spacing and responsive composition
- PDF locator 55: layout and spacing are treated as a coherent design topic.
- PDF locator 61: establish a spacing and sizing system.
- PDF locators 63–64: the scale should be deliberately structured rather than selecting arbitrary values each time.
- PDF locator 69: do not assume every screen region must be filled.
- PDF locator 72, “Grids are overrated”: a 12-column grid can simplify layout, but the source cautions against using it as a default solution for every composition.
- PDF locator 86: avoid ambiguous spacing; spacing relationships should clarify grouping.
- PDF locator 91: the type scale is presented as coordinated with the spacing/sizing scale.

**Application**
- Define a limited spacing scale and use it consistently; introduce exceptions only when content relationships require them.
- Use proximity to show which labels, values, controls and helper text belong together.
- Preserve intentional negative space; do not add panels or decorative content simply to occupy empty areas.
- Choose a grid only when it clarifies the content's relationships. Use intrinsic layout, flex or simpler structures when they fit better.
- Treat responsive layout as a re-composition of priorities and relationships, not a mechanically compressed desktop page.

**Validation**
- Check repeated gaps and alignments for consistency.
- Inspect dense data, forms, cards and navigation at mobile, tablet and desktop widths.
- Test realistic long content and localization to expose brittle fixed dimensions.

## Typography and legibility
- PDF locators 18 and 98: font choice contributes to the personality and tone of a design.
- PDF locators 107 and 115–117: line spacing and letter spacing influence legibility; tracking should be adjusted deliberately rather than used as a universal cosmetic fix.

**Application**
- Select typefaces for the product's tone, language coverage, legibility and available weights—not trend alone.
- Keep body text readable and use line-height to support scanning, especially at smaller sizes.
- Use letter spacing selectively; all-caps labels may need different treatment from normal text, but actual font rendering must be checked.
- Define typographic roles and avoid arbitrary one-off font sizes.

**Validation**
- Inspect actual rendered type at the smallest intended viewport and at 200% zoom.
- Check numerals, punctuation, mixed scripts, all-caps labels and dense metadata.
- Verify that line-height and tracking do not cause clipping or excessive wrapping.

## Color systems and semantic communication
- PDF locator 119: the source recommends using HSL as a way to reason about hue, saturation and lightness.
- PDF locators 123 and 129: a practical interface needs more than one base color and should define shades deliberately.
- PDF locators 133–136: changing lightness can affect perceived saturation; color variations should be chosen intentionally.
- PDF locator 146, “Don’t rely on color alone”: color should reinforce information, not be its only carrier.
- PDF locator 168: color can contribute to perceived depth.

**Application**
- Define semantic roles and tonal steps rather than scattering raw color values through components.
- Use HSL when its intuitive controls are useful for quick palette editing; consider OKLCH/OKLab when generating or interpolating perceptually more consistent palette steps. Neither color space replaces contrast testing.
- Check each foreground/background pair using the applicable WCAG relative-luminance contrast calculation; do not infer compliance from HSL lightness, perceived brightness, hue or a visual swatch.
- Pair status colors with explicit text or another visible cue (such as an icon or shape); ensure the cue is understandable and not color-dependent itself.
- Treat depth and elevation as optional hierarchy cues; avoid using shadows to compensate for weak layout or contrast.

**Validation**
- Test text contrast against WCAG 2.2 SC 1.4.3 (4.5:1 for normal text; 3:1 for large text), and test applicable non-text UI components/graphics against SC 1.4.11 (3:1).
- Verify status is not conveyed by color alone under SC 1.4.1; inspect grayscale and forced-colors/high-contrast modes as additional robustness checks.
- Confirm legibility and state differentiation in disabled, hover, focus, selected and error states; include focus indicators and chart/data encodings where present.

## Surface detail and visual consistency
- PDF locator 22: consistent corner treatment contributes to a coherent interface.
- PDF locator 160: elevation/shadow values should be treated as a system alongside color, typography and spacing.
- PDF locators 197–198: accent borders and background decoration can add visual detail, but should support rather than replace hierarchy.

**Application**
- Define consistent radii, border treatments, elevation levels and accent usage.
- Use decoration only after content, hierarchy, spacing and typography are working.
- Avoid mixing many corner styles, shadow intensities and accent treatments without a semantic reason.

**Validation**
- Compare components side by side across routes and states.
- Verify that decorative treatments do not lower contrast, obscure focus or imply false interactivity.

## Synthesis and limits
Refactoring UI is most useful here as a practical visual-craft source: feature-first composition, hierarchy through restraint, systematic spacing, deliberate typography and color, and consistent surface details. Its recommendations are heuristics, not WCAG requirements or universal laws. Reconcile visual advice with accessibility standards, product context, user research, localization, actual content and browser behavior before adopting it.


## Working with Images
- PDF locator 174: imagery is treated as a deliberate visual asset rather than a filler element.
- PDF locator 176: text over imagery needs reliable contrast; a fixed color choice is not sufficient when the underlying image varies.
- PDF locator 181: bitmap images can lose definition when enlarged, and the source specifically cautions against scaling icons up simply because they are vector assets. This is a narrower claim about intended icon sizing and rendering, not a general image-preparation rule.
- PDF locator 187: user-uploaded content is unpredictable and needs defensive layout and presentation decisions.

**Application**
- Use imagery only when it adds information, recognition or emotional context; avoid decorative stock imagery that competes with the task.
- Define aspect ratios, crop behavior and fallback states for image slots.
- Place text on images only with a robust contrast treatment that survives the full range of image content.
- Treat user uploads as untrusted content: constrain dimensions, preserve safe fallbacks, and prevent unexpected content from breaking layout.

**Validation**
- Test wide, tall, transparent, missing and malformed image assets.
- Check text contrast over representative light and dark image regions.
- Verify that the layout remains coherent when images fail to load or user content has unusual dimensions.

## Finishing Touches
- PDF locators 192–210 cover strengthening defaults, accent borders, background decoration, empty states, border restraint and deliberate departures from conventional boxes.
- PDF locator 203 specifically treats empty states as a designed part of the experience rather than an accidental blank screen.

**Application**
- Improve the default controls, spacing and typography before adding decoration.
- Use accent borders and background treatments to reinforce hierarchy, not to add arbitrary ornament.
- Design empty states to explain why the space is empty and provide a useful next step when one exists.
- Reduce borders when spacing, alignment and surface contrast already communicate grouping.
- Do not use visual novelty at the expense of established interaction expectations.

**Validation**
- Inspect empty, loading, error and populated states together so the interface does not feel unfinished outside the happy path.
- Remove decorative elements one at a time; retain only those that improve comprehension or brand expression.
- Check borders and background treatments in light, dark and high-contrast contexts.

## Leveling Up
- TOC printed p. 215 identifies the concluding “Leveling Up” section. The supplied source's final section is treated here as a practice-oriented conclusion, not as a separate set of prescriptive rules.
- The synthesis across the book is to improve a real interface in dependency order: task and content first, hierarchy and spacing next, then typography, color, depth, imagery and finishing details.

**Application**
- Work from the largest comprehension and task problems toward surface polish.
- Make each visual change answer a specific usability or communication problem.
- Keep a record of the before/after state and the reason for each meaningful change.

**Validation**
- Compare the final interface against its original task requirements, not only its visual appearance.
- Recheck accessibility, content, responsive behavior and interaction states after visual refinements.

## Chapter/section coverage audit

| TOC section | Evidence status |
|---|---|
| Starting from Scratch | Selected synthesis and source locators recorded |
| Hierarchy is Everything | Selected synthesis and source locators recorded |
| Layout and Spacing | Selected synthesis and source locators recorded |
| Designing Text | Selected synthesis and source locators recorded |
| Working with Color | Selected synthesis and source locators recorded |
| Creating Depth | Selected synthesis and source locators recorded across color/surface notes; dedicated chapter review remains partial |
| Working with Images | Selected synthesis added; source-page image verification remains pending |
| Finishing Touches | Selected synthesis added; source-page image verification remains pending |
| Leveling Up | Concluding synthesis added; not represented as an exhaustive chapter review |

The TOC and section locators are useful for navigation. Selected source passages and figures for eight of the nine synthesis sections have now been checked at the listed physical pages; the Typography and Legibility section remains unreviewed. This is not a page-by-page review of the checked sections. The supplied PDF has no usable title/copyright page, so exact edition/revision provenance remains unverified; see `SOURCE-IDENTITY-AND-EDITION-AUDIT.md`.
