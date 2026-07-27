# Init interview — question flow

Goal: learn just enough to fill every `{{PLACEHOLDER}}` in the templates and pick the stacks.
Keep it to 1–2 rounds. Ask in the user's language; generate everything in English.

## Round 1 — the project

Ask as one multi-question block (AskUserQuestion with multiSelect for Q1 when available):

1. **Which surfaces does the project have?** (multi-select)
   - Admin panel
   - Client portal (logged-in end-user web app)
   - Landing / marketing site
   - Mobile app
   - API / backend service
   - *"Or just describe the project and I'll work it out."*
2. **What is the product, in one sentence?** (e.g. "a booking platform for dental clinics")
3. **Repo shape** — monorepo (default) or separate repos per surface?

### Mapping a free-form description to surfaces

If the user gives a description instead of ticking boxes, infer:

| Signal in description | Surface |
| --- | --- |
| "dashboard", "back office", "manage users/content", "operators" | Admin panel |
| "customers log in", "user account", "member area", "SaaS app" | Client portal |
| "website", "marketing", "SEO", "public pages", "waitlist" | Landing |
| "iOS/Android", "on their phone", "app store" | Mobile app |
| any of the above existing → data has to come from somewhere | API (almost always) |

Confirm the inferred list back to the user in one line before building.

## Round 2 — only what the templates still need

Ask only the ones still unknown; skip anything answerable by scanning existing code:

4. **Multi-tenancy?** — do multiple organizations/companies share the deployment? (drives the
   tenancy-scoping sections of rule 05)
5. **Auth model** — email+password, OAuth providers, SSO? (rule 05 auth section)
6. **Target market / compliance** — any jurisdiction or regulation worth an ADR (payments, health
   data, GDPR region, …)?
7. **Existing constraints** — stack already chosen? Team preference that overrides a house default?
   Anything here that departs from the defaults becomes part of ADR 0001.

## If the folder already has code

Scan first (`git ls-files` or a tree listing), then only ask what the code can't answer. Detected
frameworks override nothing silently: state "I see Next.js 15 + Prisma here — I'll write the rules
around that instead of the Drizzle default" and let the user object.

## Placeholder map

| Placeholder | Filled from |
| --- | --- |
| `{{PROJECT_NAME}}` | folder name, or ask |
| `{{PROJECT_ONE_LINER}}` | Q2 |
| `{{SURFACES_TABLE}}` | Q1 — one row per surface with its chosen stack |
| `{{REPO_SHAPE}}` | Q3 |
| `{{TENANCY_MODEL}}` | Q4 ("single-tenant" if no) |
| `{{AUTH_MODEL}}` | Q5 |
| `{{DATE}}` | today, absolute (YYYY-MM-DD) |
