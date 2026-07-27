# Security and Secrets Rules

Mandatory for every task touching API routes, server code, auth, storage, webhooks, or
configuration. Baseline: **OWASP ASVS L2 + OWASP Top 10**. Security is never deferred to a later
task; exceptions are documented with risk + mitigation in the plan file **and** a debt entry. The
checklist below is mandatory but **not exhaustive** — "it wasn't on the list" never excuses a
vulnerability.

## Authentication and Sessions

- **Auth-first**: every non-public endpoint verifies the caller as its FIRST step — before parsing,
  before any work — and stops on failure. One shared guard/middleware; never per-route copies.
- Tokens: signing secret ≥ 32 chars, from env only, **no fallback default** — the server refuses to
  boot without it. Every token declares an explicit purpose/audience and each verifier checks the
  one it expects; never reuse the session audience for a new token type.
- Passwords: memory-hard salted KDF (argon2id/scrypt/bcrypt) — never md5/sha1/plain sha256. One
  hashing module is the single writer/verifier. Secret comparisons use constant-time compare,
  never `===`.
- OAuth: random `state` generated and verified; require `email_verified` before trusting a
  provider email.
- Sign-out invalidates **every** token copy (store + cookie), not just local state.
- **Rate limiting** on sign-in, sign-up, password reset, PIN/unlock, and expensive endpoints —
  backed by a durable shared store (Postgres), not an in-memory Map that resets on restart.

## Authorization {{TENANCY_MODEL}}

<!-- Multi-tenant projects — keep and adapt; single-tenant — reduce to role checks: -->
- The tenant (organization/company) is the scoping boundary. Membership is validated server-side
  per request; a client-supplied tenant id is **never** honored without a membership check.
- Every tenant-scoped query filters by tenant **in the query** — never fetch-then-filter.
- Permission checks are server-side; UI hiding is convenience, not enforcement. Know which
  permission vocabulary governs each action and never mix vocabularies silently.
- Never derive `userId` / tenant id / role from request bodies or LLM output — session only.

## Input, Injection, and Error Disclosure

- Every endpoint validates body/params/query with a schema **before use** (shared with the client
  schema, rule 02). All DB access via the ORM or parameterized SQL — never string-concatenated
  SQL, never user input in raw fragments, column names, or orderBy.
- No `eval`/`new Function`/shell execution on request-derived input; no `dangerouslySetInnerHTML`
  (or HTML-string rendering) with untrusted data; no PII or tokens in URLs or logs.
- Error responses return intentional, user-safe messages — never raw driver/library errors.
  Success/error response shapes are uniform via the shared handler helpers.

## Secrets and Configuration

- No secrets in source, tests, comments, plans, or docs — env only. Every new env var lands in
  `.env.example` (placeholder value) in the same task; keep it complete.
- Security-critical secrets fail fast at startup, never fall back. Only genuinely public values
  get the client-exposed prefix (`NEXT_PUBLIC_*` etc.) — audit that list, keep it tiny.
- Prefer one typed config module over scattered `process.env` reads.

## Storage and Uploads

- Server generates object keys — never from user-supplied filenames. Validate uploads by magic
  bytes/sniffed content type, not the client MIME string or extension; enforce size caps.
- Sensitive files are stored **private** and served only through an endpoint that re-checks the
  caller may see the record referencing the file. Public-read is an explicit, listed exception.

## Webhooks and Third Parties

- Verify signatures on every inbound webhook; process idempotently (retries happen).
- Outbound calls to user-influenced URLs are SSRF-checked (allowlist, no internal ranges).

## HTTP Hardening

- Security headers on web responses: CSP, HSTS, `X-Frame-Options`/`frame-ancestors`,
  `X-Content-Type-Options: nosniff`. CORS is an allowlist, not `*` with credentials.
