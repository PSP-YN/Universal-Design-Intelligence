# UDI Component Contract

A component is not production-ready merely because it renders.

For every reusable component document:
1. User purpose and when to use it
2. Semantic HTML element and accessible name
3. Required and optional props / content model
4. Variants and sizes
5. States: default, hover, focus-visible, active, disabled, loading, error, success
6. Keyboard interaction and focus management
7. Responsive and zoom behavior
8. Content length and localization behavior
9. Motion and reduced-motion behavior
10. Unit, interaction, accessibility and visual regression tests
11. Examples and anti-patterns
12. Known limitations and browser support

## Component maturity
- Draft: idea or initial implementation
- Experimental: used in a test project, not yet stable
- Stable: documented and tested in supported environments
- Deprecated: migration path documented
- Removed: no longer supported

## API rules
- Prefer native elements and browser behavior.
- Do not add ARIA roles that conflict with native semantics.
- Do not use clickable divs when a button or link is correct.
- Buttons trigger actions; links navigate.
- Avoid boolean prop explosions; use clear variants or composition.
- Never hide focus indicators without a replacement.
- Do not use color alone to communicate status.
