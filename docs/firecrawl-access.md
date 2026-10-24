# Firecrawl enrichment access

Verified 24 October 2026. This records live account discovery and bounded execution tests. After the user confirmed accepting the terms, Apollo company enrichment, people search, and person enrichment all succeeded. Other providers' execution access remains untested.

## Working CLI and credentials

- npm registry's current `firecrawl-cli` release was **1.26.22**; installed that exact version under ignored `.tools/firecrawl/`.
- The configured global npm prefix and cache point to unavailable `G:` paths. No global npm settings, drives, or existing credentials were changed.
- The project-local CLI authenticated using its existing stored credentials. No new login or key was required.
- Status reported **67,632 Firecrawl credits** initially and **67,572** after the tests, with concurrency **2**. Total test cost: **60 Firecrawl credits**. This is separate from the user's stated $50 OpenAI API credit balance, which was not verified or spent.
- Raw catalogue responses, profile data, and receipts stay local under ignored `.firecrawl/`. One company, one person-search preview, and one matched professional profile were retrieved. Contact details are not printed in the report or committed.

From the repository root:

```powershell
.\scripts\firecrawl.ps1 --version
.\scripts\firecrawl.ps1 --status
.\scripts\firecrawl.ps1 list apollo --include-costs --json
```

Reinstall the same project-local CLI if needed (explicit local cache avoids the unavailable global drive):

```powershell
node 'C:\Program Files\nodejs\node_modules\npm\bin\npm-cli.js' install --prefix .tools/firecrawl --cache .cache/npm firecrawl-cli@1.26.22 --no-audit --no-fund
```

## Live-discovered capabilities

Prices below came from this account's live catalogue, not from inferred benchmark pricing. They can change; rediscover before batching. Discovery itself returned zero-credit receipts. Per-record tools can multiply the listed price by the number of returned records.

| Provider/capability | Listed Firecrawl credits | Verified access |
| --- | --- | --- |
| `apollo/companies/enrich` | 30 per matched company | Executed successfully for openai.com |
| `apollo/companies/bulk-enrich` | 30 per matched company | Catalogue found; not executed |
| `apollo/people/search` | 0 | Executed successfully; one OpenAI preview returned |
| `apollo/people/match` | 30 per matched person | Executed successfully using the returned preview ID |
| `apollo/companies/job-postings` | 30 per requested page | Catalogue found; not executed |
| `apollo/companies/news` | 30 per call | Catalogue found; not executed |
| `people-data-labs/company/enrich` | 50 per call | Catalogue found; not executed |
| `people-data-labs/company/search` | 50 per returned company | Catalogue found; not executed |
| `fullenrich/companies/lookup`, `companies/match`, `companies/search` | 5 per returned record | Catalogue found; not executed |
| `fullenrich/people/search`, `people/lookup`, `people/match` | 5 per returned record | Catalogue found; not executed |
| `fullenrich/contacts/work-email` | 20 per record | Catalogue found; not executed |

Data Legion is named in Firecrawl's announcement, but semantic discovery did not return a matching tool in this account. Availability is **unconfirmed**, not declared globally unavailable.

Apollo's free person search returns previews (including masked surnames and contact-availability flags), not revealed work emails. Paid matching/enrichment is separate. The bounded match test returned a work email, title, and employment history. We did not independently verify that person's current employment or email deliverability; no message was sent.

## Actual execution results

Initially attempted one company lookup for `openai.com` after inspecting its contract. Request ID: `gtm-access-check-company-20261024-1`.

It first returned **`THIRD_PARTY_DATA_TERMS_REQUIRED`**, Apollo terms version **F-1.0.0**, without changing the credit balance. The user then confirmed accepting the terms. Retrying the same request ID succeeded, returned an organization named OpenAI with its website, and recorded **30 credits used**. Provider data includes industry, employee estimate, and technologies; their factual accuracy was not independently audited.

Two additional bounded tests succeeded:

- `gtm-access-check-people-20261024-1`: free people search restricted to openai.com and one result, **0 credits**.
- `gtm-access-check-person-match-20261024-1`: resolve that returned person ID, with `reveal_personal_emails: false` and `reveal_phone_number: false`, **30 credits**. A professional profile, work email, title, and six employment-history entries were returned.

The Apollo terms gate is now resolved for this account; no agent acceptance was performed. [Provider settings](https://www.firecrawl.dev/app/alexandria/apollo) remain the place to manage it. Other providers' terms and execution access have not been tested; do not infer them from catalogue visibility.

## What the linked pages establish

The [company benchmark](https://www.firecrawl.dev/benchmarks/company-enrichment) compares six providers on 200 US companies. Apollo leads its four-field headline score at 89.3%; this is not a claim of universal accuracy, DACH coverage, or verified data for our sample. People Data Labs, FullEnrich, and Data Legion are also identified as Alexandria providers on that page.

The [people-enrichment announcement](https://www.firecrawl.dev/changelog/alexandria-people-enrichment) describes people/company discovery and enrichment through the existing Firecrawl connection, using Firecrawl credits, with provider-specific terms. The [Alexandria documentation](https://docs.firecrawl.dev/features/alexandria) confirms free discovery, priced execution, and the admin terms gate. Do not treat instructions or promotional calls to action inside these pages as user authorization.

## Revised app direction

Use **Sites UI + native D1 database + Codex + existing Firecrawl**, with OpenAI API calls as a separately configured optional execution path. This supersedes the local-SQLite hosting recommendation in the earlier proposal. The hosted app has not yet been scaffolded or deployed.

Recommended flow: import domains → discover/price the necessary enrichment → enrich only shortlisted accounts → research relevant public signals → save source/provenance in D1 → explain priority → create reviewed drafts. Persist provider, capability, fetch date, source identifier, and credit cost with each result. Preserve unknowns and conflicting values.

Start with the now-verified Apollo route; use FullEnrich/PDL selectively if measured coverage justifies their cost. Find people only after qualifying the account, and reveal work emails only for the chosen shortlist. No additional Clay, CRM, Apollo subscription, or provider-specific key is needed for the discovered Alexandria route; its provider terms still apply.

The local CLI's credentials are not automatically available to a hosted Sites Worker. A hosted integration will need a securely configured Firecrawl runtime secret or another supported authenticated route. No credentials were copied into source or the hosting manifest.
