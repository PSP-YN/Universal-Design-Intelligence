# Frontend Foundations — Selected Chapter Notes

Scope: selected chapter-level evidence from *CSS: The Definitive Guide*, fifth edition (Eric A. Meyer and Estelle Weyl, 2023); *Learning React*, second edition (Alex Banks and Eve Porcello, 2020); and *HTML & CSS QuickStart Guide* (David DuRocher, 2021). PDF locators are extracted page indices. EPUB locators preserve section title and spine path. Current framework/specification notes take precedence where APIs or browser support have changed.

## Choose layout primitives by dimensionality

**Source:** *CSS: The Definitive Guide* — PDF locator 659.

Flexbox is described as a one-dimensional distribution system, suited to arranging content along one axis. The source cautions against using it as a substitute for two-dimensional grid alignment.

**Source:** Grid chapter — PDF locator 771.

Grid provides a generalized rows-and-columns layout system and allows grid items to be positioned independently of source order.

**Application:** use Flexbox for toolbars, button groups, navigation rows and inline control clusters; use Grid for dashboards, editorial layouts, card grids and complex forms. Preserve semantic DOM, reading and focus order even when Grid places items visually. Avoid visual reordering that makes keyboard and screen-reader sequence confusing. The source's Grid ordering discussion reinforces caution around source-order divergence — PDF locator 881.

## Treat the cascade as an explicit architecture

**Source:** *CSS: The Definitive Guide* — PDF locator 188.

Cascade layers let authors group styles and establish precedence, helping balance component-library rules with page-level overrides.

**Application:** declare layer order once; assign resets, tokens, base, components and utilities deliberately; avoid mixing unlayered author styles with layered rules without understanding precedence; keep selectors shallow; inspect computed styles when CSS Modules and third-party styles interact. Use the current CSS standards cross-check for modern cascade and browser support details.

## React effects synchronize with external systems

**Source:** *Learning React*, second edition — PDF locators 224 and 229.

The Hooks chapters describe effects as work outside the render result and show setup/cleanup patterns such as subscriptions and event listeners.

**Source:** *Learning React* — PDF locator 241.

The source distinguishes effects that run after rendering from layout effects that run before paint, reserving the latter for cases where measurement or positioning must affect the current paint.

**Application:** keep render functions pure; prefer event handlers for user actions and derived values for render-time calculations; use effects to synchronize with subscriptions, browser APIs or imperative widgets; return cleanup for listeners and subscriptions; reserve layout effects for genuine pre-paint measurement needs.

**Version guardrail:** this book predates React 19 and modern Server Components guidance. Do not copy examples blindly. Follow current React documentation for Effects, Strict Mode, Server Components, async data and framework integration. The Hooks ordering discussion at PDF locator 246 remains a reminder that Hooks must stay unconditional and top-level.

## Semantic HTML carries meaning beyond appearance

**Source:** *HTML & CSS QuickStart Guide* — EPUB section “Paragraphs”, OEBPS/text00011.html.

The semantic-elements section explains that element names communicate purpose and help browsers, assistive technologies and maintainers understand document organization. It discusses structural elements such as header, footer, article, section and main.

**Application:** choose elements by meaning, not default appearance; use meaningful landmarks and heading hierarchy; use buttons for actions and links for navigation; do not replace native semantics with generic divs and custom ARIA unless native HTML cannot express the interaction.

## Forms are structured user input

**Source:** *HTML & CSS QuickStart Guide* — EPUB section “Forms Overview”, OEBPS/text00018.html.

The chapter describes forms as groups of controls that accept different kinds of input and notes native HTML input validation.

**Application:** use the correct native input type; associate each control with a visible label; group related controls with fieldset/legend where appropriate; explain constraints before submission and provide actionable errors after validation; preserve keyboard operation and browser-native semantics. Native validation is a baseline, not a complete error-recovery experience.

## Responsive sizing and intrinsic layout

**Source:** *HTML & CSS QuickStart Guide* — EPUB sections “Background” (OEBPS/text00008.html) and “Content” (OEBPS/text00013.html).

The source contrasts fixed sizing with proportional sizing and discusses content width, device variation and box sizing. Its examples reinforce adapting layout to available space and using border-box sizing to make dimensions easier to reason about.

**Application:** prefer intrinsic sizing, min/max constraints, responsive layout primitives and content-aware widths over fixed page assumptions. The current CSS standards cross-check covers container queries, subgrid, logical properties and modern media preferences.

## Source limitations

The React book is from 2020 and the HTML/CSS guide from 2021. Use them for durable fundamentals, not current API or compatibility guarantees. The CSS book is from 2023; verify behavior against current CSS documentation and the actual browser matrix.


## Learning React — chapter-opening locator verification

**Source:** *Learning React*, second edition, Alex Banks and Eve Porcello (2020). All chapter-opening headings below were checked against the supplied PDF scan images on 2026-12-06. Page numbers are 1-based PDF physical pages, not printed-page numbers.

| Chapter | PDF physical page | Verified heading |
|---:|---:|---|
| 1 | 20 | Welcome to React |
| 2 | 30 | JavaScript for React |
| 3 | 68 | Functional Programming with JavaScript |
| 4 | 109 | How React Works |
| 5 | 130 | React with JSX |
| 6 | 171 | React State Management |
| 7 | 221 | Enhancing Components with Hooks |
| 8 | 262 | Incorporating Data |
| 9 | 331 | Suspense |
| 10 | 366 | React Testing |
| 11 | 415 | React Router |
| 12 | 437 | React and the Server |

The earlier automatic extraction also reported PDF physical pages 409 and 443. Page 409 contains a Checkbox code example referencing Chapter 7; page 443 contains a Create React App instruction referencing Chapter 5. Neither is a chapter opener. Those false positives have been removed from the canonical locator list.

This verifies chapter headings and their physical-page locators only. It does not validate the chapter syntheses, examples, or whether the book's historical React guidance remains current. Use current official React documentation for implementation decisions.
