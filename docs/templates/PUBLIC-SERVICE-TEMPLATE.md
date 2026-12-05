# Public-service portal template

Route: `/templates/public-service`

## Included

- English and Kannada language switching.
- Service category filtering, client-side search and empty state.
- Expandable source/disclaimer guidance for sample entries.
- Interactive preparation checklist.
- Illustrative application progress timeline.
- Low-connectivity messaging and privacy warning.
- Responsive layout, semantic landmarks, visible focus and reduced-motion handling.
- Metadata and sitemap entry.

## Run locally

From a full UDI clone:

```bash
cd packages/react && pnpm install && pnpm build
cd ../../templates/software-nextjs && pnpm install && pnpm dev
```

Open `http://localhost:3000/templates/public-service`.

## Before using for a real service

This is a front-end demonstration. It has no government API, live application lookup, eligibility decision engine, authentication, document upload, OTP, CAPTCHA or submission workflow. The example reference is fictional. Do not ask users to enter Aadhaar numbers, bank details, OTPs, passwords or other sensitive personal data.

For each actual service, add:

1. Responsible department and verified official source URL.
2. Last-verified date and named content owner.
3. Eligibility rules faithfully transcribed from the official source, with a review process.
4. Required documents and accepted alternatives, only when officially documented.
5. Official application link and fees/deadlines, verified before publication.
6. Kannada translation reviewed by a fluent human and tested with intended users.
7. A clear escalation/help route and accessible contact details.
8. Privacy notice, data minimization, retention policy and consent if personal data is processed.

Do not infer eligibility from unverified sources or imply government endorsement. The India.gov.in link is a general official portal reference, not proof that any sample card is a live scheme.

## Production architecture requirements

A real deployment needs server-side authorization, an auditable source registry, secure session management, input validation, rate limiting, CSRF protections where applicable, secure file handling, encryption and retention controls. Integrations must use documented official APIs or permitted channels. Keep OTP/CAPTCHA and final submission under user control unless an authorized, compliant integration explicitly supports otherwise.

For low-bandwidth use, test throttled connections and low-end Android devices; consider server-rendered content, minimal client JavaScript, compressed assets, resilient form drafts and explicit retry behavior. Do not label the application fully offline unless all required workflows work offline.

## Verification

Playwright covers search/filter, empty state, Kannada language switching, checklist interaction, demo disclaimer, automated axe WCAG A/AA checks and viewport overflow. These checks do not replace screen-reader testing, Kannada language review, security review or user testing.
