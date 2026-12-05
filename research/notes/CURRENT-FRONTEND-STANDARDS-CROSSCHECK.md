# Current Frontend Standards Cross-Check — React, Next.js and Web Vitals

Checked: 2026-12-06. This note cross-checks selected book-derived frontend guidance against current official framework and web-performance documentation. It is not a complete framework manual or a substitute for version-specific release notes.

## Project versions inspected

- `@udi/react`: React peer dependency `>=18`; development/test runtime resolves React DOM `19.3.1`.
- Next.js starter: Next.js `16.5.0`, React `19.3.1` and React DOM `19.3.1`.
- Next.js starter ESLint config imports `eslint-config-next/core-web-vitals` and `eslint-config-next/typescript`.
- The starter uses the standalone ESLint CLI (`eslint .`), consistent with Next.js 16 documentation that `next lint` has been removed.

## React 19.3 — component and state architecture

Primary references:
- https://react.dev/learn/render-and-commit
- https://react.dev/reference/react/useEffect
- https://react.dev/reference/react/hooks
- https://react.dev/reference/rsc/server-components
- https://react.dev/blog/2026/09/09/react-19-3

Cross-check:
1. Rendering should remain a pure calculation: same inputs should produce the same output, and render must not mutate external state.
2. Effects are for synchronizing with external systems (subscriptions, browser APIs, non-React widgets, network connections), not as a default mechanism for deriving state or orchestrating internal data flow.
3. Every Effect should have deliberate dependencies and cleanup when the external connection/resource requires it. Strict Mode's extra development setup/cleanup cycle is a useful test of symmetry.
4. Server Components are not interactive browser components and cannot use stateful client hooks. Add client boundaries only where interaction or browser-only APIs require them.
5. React 19.3 documents stable View Transitions and Fragment Refs. Their existence does not make animation appropriate by default; respect reduced-motion preferences and test focus, reading order and state changes.

Application to UDI:
- Keep the component library's controlled/uncontrolled APIs explicit and avoid effect-driven duplication of derived state.
- Keep browser-only behavior in Client Components and minimize the client boundary.
- Continue SSR and packed-consumer testing; add hydration mismatch assertions when introducing browser-dependent components.
- Do not add React 19.3 APIs solely because they are new; require a user-facing use case and browser/assistive-technology validation.

## Next.js 16.5 — application architecture and delivery

Primary references:
- https://nextjs.org/docs/app
- https://nextjs.org/docs/app/getting-started/metadata-and-og-images
- https://nextjs.org/learn/dashboard-app/css-styling
- https://nextjs.org/learn/dashboard-app/improving-accessibility
- https://nextjs.org/docs/app/guides/production-checklist
- https://nextjs.org/docs/app/api-reference/config/eslint

Cross-check:
1. App Router uses React Server Components, Suspense and Server Functions; choose server/client boundaries intentionally.
2. Metadata APIs (`metadata` and `generateMetadata`) belong in Server Components and should be used instead of manually duplicating `<head>` metadata tags.
3. CSS Modules provide local scoping; global styles should be deliberately rooted and production CSS order must be verified with a production build.
4. The Next.js accessibility learning path recommends `eslint-plugin-jsx-a11y` checks, semantic markup and accessible form validation. Linting catches only a subset of accessibility failures.
5. The production checklist highlights streaming/loading UI, parallel data fetching where appropriate, font/image optimization, accessible error/404 UI and authorization for Server Actions.
6. `eslint-config-next/core-web-vitals` upgrades selected performance-related lint rules to errors. It is a static guardrail, not a performance measurement.

Application to UDI:
- Keep the existing App Router, metadata API and explicit ESLint configuration.
- Maintain production builds and browser audits; development CSS behavior is not sufficient to validate production ordering.
- Treat Server Actions as server entry points that require authentication, authorization, input validation and appropriate rate limiting before production use.
- Do not treat axe, JSX lint or build success as proof of accessibility.

## Core Web Vitals — current field metrics

Primary references:
- https://web.dev/articles/vitals
- https://web.dev/articles/defining-core-web-vitals-thresholds
- https://web.dev/articles/lcp

Current good thresholds at the 75th percentile, segmented by mobile and desktop:
- LCP (loading): 2.5 seconds or less.
- INP (interaction responsiveness): 200 milliseconds or less.
- CLS (visual stability): 0.1 or less.

Cross-check:
- Core Web Vitals are field metrics, not just local Lighthouse scores.
- Report p75 by device class; a blended average can conceal poor mobile experience.
- LCP is affected by the largest visible image/text/video and also by navigation, connection and server delays.
- INP measures responsiveness across interactions; optimize long main-thread work and interaction feedback, not only initial page load.
- CLS measures unexpected movement; reserve image/media dimensions, avoid late-injected content above existing content and stabilize font/layout behavior.
- Thresholds are guidance for a good experience, not a substitute for task success, accessibility or perceived quality.

Application to UDI:
- Keep the current performance book's perceived-loading guidance, but measure LCP/INP/CLS using current field metrics.
- Add real-user monitoring only with privacy-conscious collection and consent/legal review appropriate to the project.
- Use lab tests to diagnose regressions and field data to understand user impact.
- Record route, device class, p75 value, sample size, collection period and deployment revision with every performance claim.

## Open verification

- CSS language and layout feature support still needs a dedicated current MDN/CSSWG cross-check and real-browser verification.
- The current framework docs do not remove the need for Firefox/WebKit, screen-reader and real-device testing.
- No dependency upgrade was made in this research pass; the inspected starter already resolves React 19.3.1 and Next.js 16.5.0.
