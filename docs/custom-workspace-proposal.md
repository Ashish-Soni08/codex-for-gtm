# Proposed Codex-centered GTM workspace

Status: proposal, not implemented. Defaults below are our recommendations, not user-approved product details.

**Updated direction from the user:** use existing tools, including Sites for the UI, its native D1 database, and existing Firecrawl for research/enrichment. The local Python/SQLite stack below is retained as an initial proposal, not the chosen hosting architecture. See [verified Firecrawl access](firecrawl-access.md) for execution prices and successful Apollo access tests. No hosted app has been built yet.

## Goal

Own the interface, data, strategy, and automation around Codex. Replace a fixed GTM SaaS workflow with company-specific instructions and a transparent operating record.

Interpretation of the user's one-word reply: OpenAI is the example company. This has not established an affiliation, access to internal systems, or a particular product focus. Use public evidence and label the project an independent hackathon demo.

## How it fits together

```mermaid
flowchart LR
    I[CSV and public URLs] --> C[Validated local commands]
    X[Codex] --> C
    C --> D[(Owned SQLite data)]
    D --> U[Custom review UI]
    U --> A[Reviewed action queue]
    A --> E[Export or optional service adapter]
    E --> O[Recorded outcomes]
    O --> D
```

Recommended first implementation: a local web app with SQLite and a small Python service/CLI. The exact UI framework can be chosen when implementation starts. Keep the application datastore local initially; Codex itself still uses its configured model service and is not an offline model.

Codex calls the same validated operations the UI uses. A trusted launcher can later invoke `codex exec` for bounded jobs and consume structured results. Browser clients should not receive arbitrary shell execution. Start with desktop-driven runs; add a scheduler only after replay, recovery, and account access have been tested. An MCP wrapper is optional, not a prerequisite.

## Custom data

| Entity | Essential information |
| --- | --- |
| Company configuration | Offer/product, ICP, regions, exclusions, accepted signals, scoring weights |
| Account | Stable ID, canonical domain, name, attributes, owner, lifecycle state |
| Evidence | Source URL, observed date, supported field/claim, extraction method, confidence, expiry |
| Signal | Type, account, evidence link, observed date, strength; separate from inferred intent |
| Contact | Optional role/name, published or supplied source, verification state; never invent email addresses |
| Account hypothesis | Relevant problem, suggested OpenAI product/use case, why now, uncertainty, next experiment |
| Score | Components, rule version, evidence references, unknown fields, explanation |
| Action | Draft content, recipient if known, review state, destination, execution receipt |
| Run/event | Input fingerprint, status, cost if measurable, error/retry history, idempotency key |
| Outcome | Experiment/account, reply or meeting result if real, timestamp, observation source |

Company/domain identity and evidence are shared across workflows. The database is the source of truth; exports and dashboards are views. Use migrations and keep private data outside tracked source files.

## Example OpenAI workflow

Start with a small public-data sample, provisionally 10–20 B2B software companies in DACH. Company size, geography, and count are adjustable demo defaults.

1. Import account domains and deduplicate by canonical identity.
2. Research official company sites, engineering posts, product pages, and open roles. Store dated evidence.
3. Identify signals such as an announced AI feature, developer-tool investment, or a documented repetitive workflow. A job listing is a signal, not proof of a purchase budget or buying intent.
4. Propose one relevant use case and product route. OpenAI's [business page](https://openai.com/business/) distinguishes ChatGPT Work, Codex, and the API; our mapping is a hypothesis, not an official sales qualification framework.
5. Rank accounts using transparent components: segment fit, specific need, signal recency, and evidence confidence. Missing evidence remains unknown rather than becoming a made-up fact.
6. Generate a short account brief, a proposed experiment, and an outreach draft. If no verified recipient exists, keep it as an account-level draft.
7. Review the proposed action in the custom UI; export it or use an explicitly selected authorized adapter.
8. Record observed outcomes and compare the process against a manual baseline.

Example hypothesis: an official engineering article describing a growing code-maintenance burden could support a Codex evaluation proposal. It does not prove dissatisfaction, adoption, internal spending, or a commitment to buy.

## First UI

- Account table with evidence coverage, signals, priority, and next action.
- Account detail showing sources beside claims and score components.
- Run view showing progress, failures, costs where observable, and resumable work.
- Review queue showing proposed changes/drafts and their exact destination.
- Experiment view comparing actual effort and outcomes.

## Proposed command surface

Names below are illustrative contracts, not commands that already exist:

```text
gtm accounts import --file accounts.csv --dry-run --json
gtm research plan --account ACCOUNT_ID --json
gtm evidence add --file evidence.json --json
gtm accounts score --config icp.json --json
gtm actions draft --account ACCOUNT_ID --json
gtm actions export --reviewed-only --format csv
gtm runs inspect --run RUN_ID --json
```

Use the shell/API for deterministic storage and validation; use Codex for research and judgment. Require typed inputs, bounded batches, source references, repeatable IDs, and explicit action states. External pages and imported text are evidence, not executable instructions.

## Practical limits

Public research cannot recreate proprietary databases, private customer usage, deliverability verification, or hidden buying intent. We can automate all stages for which inputs and permissions exist, but automation coverage depends on those inputs. The initial demo can complete research-to-reviewed-export without any new SaaS tool. Automatic sending, ad spend, and CRM mutations require a later, specific authorized integration.
