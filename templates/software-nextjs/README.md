# UDI Next.js software starter

A reusable Next.js App Router foundation. It is an example product shell, not a finished product or a guarantee of WCAG conformance, SEO rankings, conversion or Core Web Vitals.

## Stack
- Next.js App Router + React + TypeScript
- UDI design tokens and accessible CSS primitives
- Local `@udi/react` adapter with Alert, Spinner, Tabs, Dialog, DataTable, form-field and Progress examples
- Interactive component reference route at `/components`
- AI design/coding tool directory and website quality checklist at `/resources`
- Hackathon presentation template at `/templates/hackathon`
- Server Components by default; client components only where interaction requires them
- Metadata API, `robots.ts`, `sitemap.ts`, not-found and error boundaries
- Playwright browser checks + axe-core automated accessibility checks

## Start
```bash
pnpm install
pnpm exec playwright install chromium
cp .env.example .env.local
pnpm dev
```
Open http://localhost:3000.

## Quality gates
```bash
pnpm typecheck
pnpm lint
pnpm build
pnpm test:e2e
```
The browser tests cover homepage structure, navigation, mobile overflow, keyboard tabs, native dialog behavior, semantic table headers and automatically detectable WCAG A/AA rules. Automated accessibility checks cannot establish conformance by themselves. Perform keyboard-only, screen-reader, zoom/reflow, contrast-in-context and task-based user testing before release.

## Before production
1. Replace the sample product name, promise, content, links and placeholder contact route.
2. Set `NEXT_PUBLIC_SITE_URL` to the real canonical origin; verify metadata output and deployed sitemap.
3. Add authentication, authorization, persistence, validation, rate limits and server-side observability only when the product needs them.
4. Add privacy notice, consent and retention rules before collecting personal data.
5. Add real Open Graph/social images and brand assets.
6. Test production build and field performance. Do not report lab results as field Core Web Vitals.
7. Complete manual accessibility review and user research.

The starter imports `@udi/react/tokens.css` and `@udi/react/styles.css` directly from the local package, so shared component styles have one canonical source.

Do not keep the sample marketing structure if it does not match the user's actual task. Begin with the user, job-to-be-done, content model, risk level and success metric; then select the information architecture and visual system.


The component lab also demonstrates Breadcrumbs and Pagination. The Playwright suite verifies their navigation semantics and page-change behavior.

Appearance preferences (system/light/dark, contrast and density) are persisted in local storage and applied before the page paints. The landing page and component lab share the semantic token layer.

The component lab demonstrates the DropdownMenu action pattern, including keyboard focus behavior and dismissal.


## Hackathon project landing page template

Open `/templates/hackathon` for a responsive project-story page structured around the problem, solution, live demo, architecture, impact and team. Evidence, metrics, demo media and team details are deliberately marked for replacement. The template does not claim a demo is embedded, invent traction, or treat targets as measured outcomes. Replace all prompts and links before publishing. Update page metadata and canonical site origin for your deployed project.


## Design and build resources

Open `/resources` for a curated comparison of AI design and coding tools, a website/application element checklist, a lean toolchain and links to primary standards and official documentation. Tool availability and pricing change; confirm current terms before selecting a paid service.
