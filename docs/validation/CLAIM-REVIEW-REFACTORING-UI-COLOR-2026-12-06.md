# Claim Review — Refactoring UI: Color Systems and Semantic Communication

**Review date:** 2026-12-06  
**Source passages:** supplied *Refactoring UI* PDF, physical pp. 119, 123, 129, 133–136, 146 and 168.  
**Review type:** assistant-assisted source/claim audit against the supplied passage text and current W3C standards. This is not human editorial acceptance, and the exact local PDF revision remains unverified (see `SUPPLIED-SOURCE-PROVENANCE-EXCEPTIONS.md`).

## Claim decisions

| ID | Synthesis claim | Source evidence | Assessment | Required wording / implementation constraint |
|---|---|---|---|---|
| C1 | HSL is a more intuitive way to reason about colors than hex/RGB | PDF p. 119 says HSL exposes hue, saturation and lightness in terms the author considers more intuitive for designers | **Retain with scope** | Describe as an author-recommended palette-editing convenience, not as a universally better representation or perceptually uniform model. |
| C2 | Define a deliberate set of shades rather than generating many near-duplicate values | PDF pp. 123, 129 discuss the limitations of simplistic palette generators and recommend defining a fixed shade set | **Retain as heuristic** | Present as a maintainability/consistency practice. The exact number and spacing of shades must follow product states, contrast needs and brand constraints. |
| C3 | HSL lightness changes can affect saturation and perceived brightness; adjust saturation/hue to manage appearance | PDF pp. 133–136 discuss the interaction between HSL lightness, saturation and hue-dependent perceived brightness | **Revise / qualify** | Do not present the source's hue-rotation or HSL-brightness method as a modern perceptual color model, universal formula or contrast technique. CSS Color 4 explains HSL lightness is the mean of gamma-corrected RGB components and does not correspond to perceived lightness across hues; OKLCH provides a more perceptually uniform alternative. |
| C4 | Color should not be the sole carrier of status or information | PDF p. 146 shows red/green metric changes supplemented with directional icons | **Retain; align to standard** | Use a visible non-color cue such as text, iconography or shape, and ensure its meaning is clear. WCAG 2.2 SC 1.4.1 is Level A and prohibits color as the only visual means of conveying information. |
| C5 | Lighter/darker colors can suggest raised/inset depth | PDF p. 168 describes lighter objects as appearing closer and darker objects as farther away, especially with same-color shades | **Retain as visual heuristic** | Do not equate perceived depth with measured contrast, semantic elevation, or a platform's interaction model. Test actual components and themes. |
| C6 | Palette choices should be checked against their actual surface and text role | Synthesis application derived from the source's palette guidance; normative acceptance criteria come from current standards | **Retain and make measurable** | Apply WCAG 2.2 SC 1.4.3 for text (4.5:1 normal text; 3:1 large text) and SC 1.4.11 for applicable non-text components/graphics (3:1). Calculate from actual rendered color pairs, not HSL lightness or visual intuition. |

## Current standards cross-check

1. **WCAG 2.2 SC 1.4.1 — Use of Color (Level A):** color cannot be the only visual means of conveying information, indicating an action, prompting a response or distinguishing an element. This directly supports the source's color-plus-icon example. The visible alternate cue must itself communicate the distinction.
2. **WCAG 2.2 SC 1.4.3 — Contrast (Minimum) (Level AA):** text and images of text require 4.5:1 contrast, with 3:1 for large text and stated exceptions. This is a luminance-based calculation; hue or HSL lightness alone is not a pass criterion.
3. **WCAG 2.2 SC 1.4.11 — Non-text Contrast (Level AA):** visual information needed to identify UI components and graphical objects requires 3:1 contrast against adjacent colors, subject to the criterion's scope and exceptions. This applies to meaningful icons/indicators when they are necessary to understand the interface.
4. **CSS Color Module Level 4:** HSL is useful for intuitive editing, but its lightness is the mean of gamma-corrected RGB components and does not correspond to perceived lightness across hues. The specification describes OKLCH as having improved hue and chroma uniformity compared with CIE LCH. Use OKLCH/OKLab where perceptual palette interpolation matters; still run WCAG contrast checks separately.

## Primary references

- W3C, [Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/), especially SC 1.4.1, 1.4.3 and 1.4.11.
- W3C WAI, [Understanding SC 1.4.1: Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html).
- W3C WAI, [Understanding SC 1.4.3: Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html).
- W3C, [CSS Color Module Level 4](https://www.w3.org/TR/css-color-4/), sections on HSL and OKLab/OKLCH.

## Acceptance criteria for a UDI-derived color system

- Semantic color tokens are defined for roles and states, not only raw hue names.
- Every text foreground/background pair meets the applicable WCAG 2.2 SC 1.4.3 ratio in all supported themes and states.
- Meaningful icons, control boundaries and state indicators meet applicable SC 1.4.11 non-text contrast requirements.
- Success, warning, error, selected and trend states are not distinguished by color alone; visible text or another clear cue remains available.
- Forced-colors, grayscale, keyboard focus and disabled/hover/selected/error states are inspected; automated contrast output is retained with the design review.
- Palette interpolation/model choice (HSL vs OKLCH) is documented separately from accessibility conformance.

## Limits / disposition

- The source is a practical design book; these recommendations are not themselves normative accessibility criteria.
- The current CSS Color 4 document is a W3C specification track document; its perceptual-model discussion does not replace WCAG conformance testing.
- This is a targeted review of one synthesis section, not a review of all Refactoring UI claims or all 311 library entries.
- Local PDF edition/revision remains an unresolved provenance exception. No manifest claim state was changed and no human reviewer/date was fabricated.
