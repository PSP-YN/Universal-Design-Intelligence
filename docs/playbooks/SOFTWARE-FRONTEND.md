# Software and Frontend Production Playbook

## Purpose
Produce usable, accessible, responsive, reliable and visually distinctive software. Use the lightest stack that meets requirements. The design system is framework-neutral; adapters may target React/Next.js, Vue, Svelte, Angular or plain HTML/CSS/JS.

## A. Discovery
1. Identify user roles and top tasks.
2. Map the current pain point and desired outcome.
3. Review competing products and relevant conventions.
4. Identify device, connectivity, language and accessibility context.
5. Write a product brief and measurable acceptance criteria.

## B. Information architecture
- Group by user goals, not internal org charts.
- Keep navigation labels concrete and predictable.
- Define page hierarchy, URL structure and content relationships.
- Map primary, secondary and recovery journeys.
- Minimize steps only when comprehension and error prevention remain intact.

## C. Design direction
Choose one clear direction based on brand, audience, product category and content. Record:
- Mood and visual references
- Type scale and font rationale
- Color roles and contrast
- Grid, spacing and density
- Shape, border, shadow and elevation rules
- Icon and illustration style
- Motion principles
- What the design deliberately avoids

Do not use the same visual recipe for every product. A rural public-service tool, developer SaaS, student project and luxury brand need different visual languages.

## D. Component contract
Each component documents:
- Purpose and when to use
- Anatomy and semantic element
- Variants and sizes
- States: default, hover, focus, active, disabled, loading, error, success
- Keyboard behavior and accessible name
- Responsive behavior
- Content constraints
- Examples and anti-examples
- Tests

## E. Frontend architecture
- Semantic HTML first; CSS for presentation; JavaScript for behavior.
- TypeScript for non-trivial applications where it reduces defects.
- Separate domain logic, data access, presentation and routing.
- Prefer composition and explicit interfaces over giant components.
- Define loading/error/empty/success states for every data-backed view.
- Keep state local unless sharing is required.
- Validate untrusted input and enforce permissions on the server.
- Use progressive enhancement when practical.
- Keep dependencies and bundle size justified.

## F. Responsive strategy
Use content-driven breakpoints. Test at representative widths, including narrow 320–360 px screens, common phones, tablets and wide desktops. Use fluid sizing, flexible layouts and container-aware components. Do not design only for named device models.

## G. Verification
- Unit and component tests for logic and states.
- Integration tests for data and navigation.
- End-to-end tests for critical journeys.
- Playwright for browser automation.
- axe-core plus manual keyboard and screen-reader review.
- Visual regression snapshots under controlled fonts, viewport and data.
- Lighthouse/PageSpeed and real-user metrics for performance.
- Test on at least one Chromium browser and additional target browsers where relevant.

## H. Search and sharing
- Server-render or statically render important public content where appropriate.
- Ensure meaningful content is available to crawlers.
- Unique title and description per page.
- Canonicals, sitemap, robots and redirects configured correctly.
- Open Graph/social preview metadata.
- Structured data only when accurate and eligible.
- Useful headings, clear entity names, authorship and sources.
- For AI answer visibility: answer real questions directly, publish original evidence and keep facts attributable. Do not keyword-stuff or manufacture FAQ/schema content.

## I. Launch
Run all applicable quality gates. Record build commit, test date, browser matrix, performance data, accessibility findings, unresolved issues and rollback plan.
