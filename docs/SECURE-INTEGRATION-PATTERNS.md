# Secure application integration patterns

This guide defines the security boundary for extending the UDI Next.js starter beyond its local demonstrations. It is a design and review contract, not a drop-in authentication provider or production backend. Select and configure a real identity provider, database and deployment platform for each consuming project.

## Boundary: what the starter does and does not provide

The current `/api/projects` route returns a fixed in-memory fixture and validates query parameters. It demonstrates server-side filtering, sorting and pagination. It does **not** authenticate a caller, authorize access to records, isolate tenants, persist data, rate-limit requests or write audit events.

Do not connect private or customer data to that route until those controls are implemented and tested. Hiding a navigation item or disabling a button is not authorization.

## Recommended request pipeline

For every protected read or write, enforce this order on the server:

1. Parse the request and enforce size/type limits.
2. Resolve the session from a trusted, server-verified source.
3. Reject unauthenticated requests.
4. Load the resource through a tenant-scoped query (not a global query followed by a client-side filter).
5. Check the actor's permission for the requested operation and resource.
6. Validate all input against a strict allowlist and business invariants.
7. Execute the smallest transaction that satisfies the operation.
8. Emit a privacy-minimized audit event for security-relevant changes.
9. Return a typed, non-sensitive result; never expose secrets or internal exception details.

Authorization must be repeated for every request. A previously rendered page, cached response, client-side role or hidden control is not proof of permission.

## Authentication adapter contract

Keep the identity provider behind a small server-only adapter. The application should expose a function conceptually equivalent to:

```ts
type Actor = {
  userId: string;
  tenantId: string;
  roles: string[];
};

async function requireActor(): Promise<Actor> {
  // Verify the provider session/token on the server.
  // Return only trusted, minimal identity claims.
  // Throw/return an unauthenticated result when absent or invalid.
}
```

The example is a contract, not a complete implementation. Do not trust a user ID, tenant ID, role or email supplied in form data, query parameters, headers controlled by the browser, local storage or React props. Validate token issuer, audience, expiry and signature through the provider's supported server SDK. Prefer secure, HttpOnly, SameSite cookies for browser sessions and protect session secrets with the deployment platform's secret manager.

## Authorization and tenant isolation

- Deny by default. Define permissions per action and resource, not only broad UI roles.
- Derive tenant scope from the verified actor/session, never from a submitted `tenantId`.
- Include tenant scope in the database query itself and in unique constraints where appropriate.
- Check ownership or explicit sharing before reading, updating, exporting or deleting an object.
- Re-check authorization inside the transaction for sensitive writes to reduce time-of-check/time-of-use gaps.
- Avoid insecure direct object references: changing an ID in a URL must not grant access to another user's record.
- Keep privileged service-role keys on the server. Never prefix them with `NEXT_PUBLIC_` or bundle them into client code.
- Treat role names from an identity provider as claims that require mapping to application permissions; do not assume every claim is current or sufficient.

A secure repository query should be structurally tenant-scoped, for example:

```sql
SELECT id, name, status
FROM projects
WHERE tenant_id = :verified_actor_tenant
  AND id = :requested_project_id;
```

The placeholder `:verified_actor_tenant` must come from the verified server-side actor, not from the request.

## Server Actions and Route Handlers

Treat every Server Action and Route Handler as a public HTTP entry point. Server Actions are not private merely because they are imported by a Server Component.

For each mutation:

- Resolve the actor and authorize the exact operation inside the action.
- Parse `FormData` explicitly; reject missing, repeated, unexpected or oversized fields.
- Validate IDs and enums against allowlists. Never interpolate user input into SQL, shell commands or filesystem paths.
- Re-fetch the target record under the actor's tenant scope before mutation.
- Use parameterized database queries and database constraints as a second line of defense.
- Make retries safe where possible with idempotency keys or unique operation constraints.
- Return field-level validation errors separately from unexpected server failures.
- Do not return raw database rows, stack traces, provider tokens or internal exception messages.

Route Handlers should additionally validate HTTP method, content type, body size, query parameters and response caching policy. For authenticated user-specific responses, set an explicit private/no-store policy unless a reviewed cache design proves otherwise.

## Input validation and data integrity

Client validation is useful for feedback, but server validation is authoritative.

- Apply length, range, format and enum bounds before expensive work.
- Normalize text consistently; preserve the original only when the use case requires it.
- Reject unknown keys for security-sensitive payloads rather than silently accepting mass-assignment fields.
- Use database constraints for uniqueness, foreign keys and invariant enforcement.
- Validate file uploads by size, content signature and allowed media type; store outside executable/public paths and scan when risk warrants it.
- Encode output for its destination. Avoid rendering untrusted HTML; sanitize with a maintained sanitizer if rich HTML is a real requirement.
- Keep secrets and personal data out of logs, analytics events, URLs and error messages.

## Data fetching, caching and client state

- Fetch protected data on the server when practical, using the verified actor to scope the query.
- Do not put session tokens, privileged keys or sensitive personal data in query keys, browser storage or serialized props.
- Scope cache keys by the minimum stable authorization context needed; clear client caches on sign-out or account/tenant switch.
- Never use a shared cache for user-specific data unless the cache key and invalidation strategy enforce authorization isolation.
- Use `AbortSignal` to cancel obsolete client requests, but do not treat cancellation as authorization or transaction rollback.
- Avoid optimistic updates for high-impact operations unless rollback and server reconciliation are implemented.
- Treat client-supplied totals, permissions, selected rows and status values as untrusted.

## Abuse controls and observability

Before exposing a route publicly, decide whether it needs per-user, per-tenant and/or per-IP rate limits; request-size limits; bot/abuse controls; timeouts; concurrency bounds; and pagination ceilings. Rate limits should be enforced at a trusted server or edge boundary, not only in the browser.

Log security-relevant outcomes with a request/correlation ID, actor and tenant identifiers where policy permits, action, resource type, outcome and timestamp. Do not log credentials, full session tokens, raw form bodies or unnecessary personal data. Define retention, access controls and alert thresholds before collecting logs.

## Security test matrix

Add tests for the actual provider and persistence adapter before calling an integration production-ready.

| Area | Required negative test |
| --- | --- |
| Authentication | Missing, expired, malformed and wrong-audience session/token is rejected |
| Tenant isolation | Actor A cannot read, update, export or delete tenant B records by changing IDs or request fields |
| Authorization | Authenticated user without the required permission is denied on the server |
| Input validation | Unknown keys, invalid enums, oversized strings, invalid IDs and malformed bodies are rejected |
| Data access | SQL values are parameterized; tenant predicate is present for every protected query |
| Caching | User A's response is never served to user B; sign-out/account switch clears relevant client state |
| Abuse | Rate limits, body limits, pagination caps and timeouts behave as specified |
| Errors/logging | Responses reveal no stack traces/secrets; logs omit credentials and unnecessary raw content |
| Mutations | Duplicate submissions and retries do not create duplicate high-impact effects |
| Files | Disallowed type, oversized file and mismatched content signature are rejected |

Use seeded test tenants and actors with intentionally overlapping object IDs. Assert both the HTTP/action result and the persisted database state; a 403 response alone does not prove that no unauthorized side effect occurred.

## Production readiness gate

Do not replace the starter's static fixture with real user data until all of the following are true:

- A real provider session is verified server-side.
- Every read/write has server-side authorization and tenant isolation.
- Database constraints and parameterized queries enforce data integrity.
- Validation, rate limits, request limits and safe error handling are in place.
- Security tests cover both allowed and denied paths, including cross-tenant attempts.
- Audit/operational logging and privacy retention are defined.
- Secrets are stored outside source control and never shipped to the browser.
- Deployment configuration, backups, incident response and rollback have been reviewed.

A successful build, an axe scan or a local demo does not establish any of these controls.
