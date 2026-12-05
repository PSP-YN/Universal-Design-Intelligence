# Current CSS Standards Cross-Check — Layout, Cascade and Accessibility

Checked: 2026-12-06. This note cross-checks the CSS: The Definitive Guide and the typography/grid sources against current MDN documentation. Browser support must still be tested against the actual target browser matrix.

## 1. Grid layout and subgrid

Primary references:
- https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout/Subgrid
- https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment/Container_queries

Cross-check:
- CSS Grid remains appropriate for two-dimensional page and component composition; Flexbox remains useful for one-dimensional distribution.
- **subgrid** allows a nested grid to use parent grid tracks, which helps align nested card/form content to shared columns or rows.
- MDN identifies subgrid as Baseline Widely Available, with cross-browser availability since September 2023.
- Do not add nested grids or subgrid automatically. Use them where shared track alignment solves a real layout problem.

Application:
- Prefer a content-derived grid and intrinsic sizing over a fixed 12-column template on every page.
- Use subgrid when nested components must align to a parent rhythm; retain a simpler independent layout when that relationship does not matter.
- Verify long text, translated content, variable card heights and narrow viewports.

## 2. Container queries and responsive components

Primary references:
- https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment/Container_size_and_style_queries
- https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment/Container_queries

Cross-check:
- Media queries respond to viewport/environment features; container size queries respond to the dimensions of a declared ancestor container.
- Size-query containers require **container-type: inline-size** or **size** (or the **container** shorthand). This introduces containment behavior and should be chosen deliberately.
- Container query units such as **cqi** are relative to a query container's inline size.
- MDN documents fallback compositions using Grid/Flexbox plus media queries for environments without the desired container-query behavior.
- Style, scroll-state and anchored query capabilities are distinct from basic size queries; do not assume every query type has identical support.

Application:
- Use viewport breakpoints for page-level navigation and shell composition.
- Use container queries when reusable components appear in different widths inside the same viewport, such as cards in sidebars, dashboards or split panes.
- Avoid circular sizing assumptions; test how containment affects intrinsic sizing.
- Provide a coherent base layout before adding enhanced container-query rules.

## 3. Logical properties and internationalization

Primary references:
- https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values
- https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values/Sizing

Cross-check:
- Logical properties express dimensions and edges relative to the writing mode, using inline/block and start/end rather than assuming left/right/top/bottom.
- **inline-size** and **block-size** correspond to width/height in horizontal writing modes but adapt to vertical writing modes.
- Logical margin, padding, border and inset properties reduce direction-specific overrides in RTL and vertical writing contexts.

Application:
- Prefer margin-inline, padding-inline, inset-inline, border-inline and logical sizing in reusable components.
- Keep physical positioning only where the requirement is truly physical (for example, a fixed physical media crop).
- Test LTR and RTL layouts with real content; dir="rtl" alone does not prove the full layout is correct.

## 4. Cascade layers, specificity and CSS nesting

Primary references:
- https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Introduction
- https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Cascade_layers
- https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Nesting
- https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Nesting/Using

Cross-check:
- The cascade considers relevance, origin/importance, layer precedence, specificity, scoping proximity and source order.
- For normal author declarations, unlayered styles outrank normal styles in named cascade layers. Important declarations reverse layer order.
- Declare layer order deliberately and avoid mixing layered component styles with unlayered overrides unintentionally.
- Native CSS nesting is parsed by the browser and has its own specificity behavior; it is not identical to Sass nesting.
- Nested selectors can increase specificity through the nesting selector's relationship to :is(); deep nesting can make overrides harder to reason about.

Application:
- If using layers, declare their order at the start (for example, reset, tokens, base, components, utilities) and import third-party styles into an intentional layer.
- Keep selector specificity shallow and component boundaries explicit.
- Use CSS nesting for readability, not to create deeply coupled descendant selectors.
- Use @supports for optional enhancements where a graceful fallback is needed; a positive feature query only proves the browser recognizes the declaration, not that the feature is bug-free.

## 5. User preferences: reduced motion, contrast and forced colors

Primary references:
- https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Media_queries/Using_for_accessibility
- https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/%40media/prefers-reduced-motion
- https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Color_adjustment
- https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/%40media/forced-colors

Cross-check:
- prefers-reduced-motion: reduce signals a user preference for minimized non-essential movement; it does not literally mean every animation must always be removed.
- prefers-color-scheme, prefers-contrast and forced-colors expose user-agent/system preferences that can affect color presentation.
- Forced-colors mode intentionally applies a constrained palette. MDN advises against creating a completely separate design for forced-colors users; make targeted corrections only where browser color adaptation makes content or controls unusable.
- forced-color-adjust should be used cautiously because opting out can remove an important user-selected contrast adaptation.

Application:
- Provide reduced-motion alternatives for non-essential animation, transitions and parallax; preserve essential state information without relying on motion.
- Do not override forced colors globally or hard-code colors that defeat user settings.
- Preserve recognizable boundaries and focus indicators in forced-colors mode.
- Test system high-contrast/forced-colors behavior in an actual supporting browser and OS; a simulated CSS screenshot is not equivalent.

## 6. Validation protocol

1. Test the actual supported browser matrix; do not infer compatibility from a single Chromium run.
2. Check responsive page and component behavior independently (viewport and container widths).
3. Test LTR, RTL and long translated content.
4. Test keyboard focus, hover/focus states, reduced motion, forced colors and zoom/reflow.
5. Check the computed cascade when third-party styles, layers and CSS Modules interact.
6. Use @supports only as a syntax/feature-presence gate; still test actual behavior and fallback quality.
7. Record browser/version, OS, viewport, feature, expected fallback and observed result.

## Application boundary

These notes summarize current MDN guidance, not a universal browser-support guarantee. CSS specifications and browser implementations continue to evolve. Verify compatibility against the target audience's actual browser/device data and use real-browser tests before shipping advanced layout or preference-sensitive styling.
