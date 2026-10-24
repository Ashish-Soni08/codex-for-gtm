# Capability audit

Snapshot: 24 October 2026. Based on the session tool inventory, installed skill files/frontmatter, live plugin-directory discovery, local Codex CLI help, and successful GitHub CLI operations. A listed capability is not proof that every account, data scope, or operation has been authorized or tested.

**Later clarification:** prioritize existing tools: Sites UI and native D1 storage, Codex, and existing Firecrawl. Firecrawl CLI 1.26.22 is authenticated; Apollo company enrichment, people search, and person/work-email enrichment passed live tests after the user accepted provider terms. See [the live access report](firecrawl-access.md). Initial assumptions below about needing local storage or an extra enrichment connection are superseded by this direction.

## Decision after user clarification

Build around Codex and our own application/data. **No new GTM plugins are required.** Clay and HubSpot were initially suggested before the user clarified this preference; those suggestions are superseded as project dependencies. Neither was installed by this work.

## What we have

| Layer | Confirmed capability | Practical use and limit |
| --- | --- | --- |
| Codex desktop/CLI | Local executable present; `exec --help` inspected | Run workspace commands, research, generate structured proposals, edit project code |
| GitHub | Plugin listed installed; CLI authenticated as Ashish-Soni08; private repo created | Version control and challenge handoff; connector profile call initially timed out |
| Web research | Search and official-page retrieval succeeded | Public account/market evidence; not private customer usage or guaranteed contact data |
| Gmail | Directory lists installed; read/draft/send tools exposed | Optional reviewed outreach/reply work later; mailbox access not tested and no messages read or sent |
| Google Drive | Directory lists installed; Docs/Sheets/Slides tools exposed | Optional source material and exports; no file access tested |
| Google Calendar | Directory lists installed; availability/event tools exposed | Optional scheduling after an explicit request; no calendar access tested |
| Local data/code tools | Shell, Git, Python runtime, file tools | Own database, import/export, metrics, and bounded workflow commands |
| Browser/computer tools | Tools and relevant skills available | Fallback for supported public research/UI checks; not a substitute for licensed datasets or reliable APIs |

## Relevant existing skills

These are reusable instructions, not data services. Entries were found in the installed catalog; selected frontmatter and file paths were checked. This is a capability audit, not a claim that every workflow was executed or fully reviewed.

| Need | Existing skills | What remains to implement |
| --- | --- | --- |
| Public company and prospect research | Sales: enrich-company-and-contact-data, sales-company-research | Our ICP configuration, evidence schema, research adapters |
| Prioritization and account views | Sales: seller-account-dashboard, analyze-account-signals | Our scoring model, explanations, account list and detail UI |
| GTM measurement | Data: design-kpis, validate-data, build-dashboard | Event definitions, baseline, experiment and outcome storage |
| Reliable Codex commands | cli-for-agents | Structured output, validation, dry runs, retries, idempotent operations |
| Codex tool integration | mcp-builder, openai-developers:agents | Optional adapter after local commands work; neither is required for the first demo |
| Company-specific workflow instructions | skill-creator | A future repo-local GTM skill that uses our commands and configured ICP |
| App and visual assets | Sites, frontend-design, Creative Production, presentations | Only use the relevant workflow when building a UI or pitch asset |

`automate-me` concerns the user's working style, not business-workflow automation; it is not the right implementation skill for this task. Installing more general skills will not provide missing CRM data or provider access.

## Optional providers discovered, not required

| Provider | Directory state | Why it might matter later |
| --- | --- | --- |
| Clay | Available, not installed | Paid enrichment/data coverage; not part of our chosen core |
| HubSpot | Available, not installed | Optional customer CRM adapter |
| Salesforce | Disabled by administrator; not available to install in this workspace | Customer-specific integration would require a supported authorized route |
| Apollo.io | Available, not installed | Licensed contact/company data if public evidence is insufficient |
| Slack | Available, not installed | Team notifications if needed |
| Windsor.ai | Available, not installed | Marketing-data access; described write capabilities vary by platform |
| PostHog, Mixpanel, Amplitude | Available, not installed | Existing product-usage data, if the company authorizes access |

Searches also included Smartlead, Instantly, n8n, and Zapier, but did not establish an exact plugin match. Search results are not exhaustive; do not label these services globally unavailable.

## What actually needs connecting

1. **Now:** existing Codex sign-in and the created GitHub repository. No new GTM account is required for the proposed public-data demo.
2. **Input:** a user-chosen account CSV and public source URLs. Store private uploads locally outside Git.
3. **Later, if needed:** the company's actual CRM, licensed enrichment provider, approved sending account, or analytics store. Add only the adapter needed for the chosen workflow.
4. **For an unattended hosted product:** choose and verify a deployment/runtime/authentication route. Desktop plugin connections are not automatically backend credentials. A separate OpenAI API integration would have its own credential/billing setup; no API key was requested or created here.

Codex can operate the custom application through a narrow local CLI first. Official [developer commands](https://learn.chatgpt.com/docs/developer-commands#codex-exec) document noninteractive runs and JSON event output; local help also exposes schema-constrained final output. This verifies a useful integration surface, not an already working app or scheduler.
