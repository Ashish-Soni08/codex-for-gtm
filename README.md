# Codex for GTM

A custom GTM workspace built around Codex, for the DevDay Community Hackathon in Berlin on 24 October 2026.

**Direction:** own the application, data model, and workflows. No Clay, HubSpot, Salesforce, or other GTM platform is required. Clay is a workflow reference from the supplied video, not a dependency.

**Current state:** research, architecture proposal, and an installed OpenUI agent scaffold. The local page runs, but the first chat request returns a missing-gateway-key error. The custom GTM application is not yet implemented. Bounded Firecrawl enrichment checks succeeded; no customer systems were changed and no outreach was sent.

The user named **OpenAI** as the example company. We provisionally interpret this as designing a GTM workflow for OpenAI using public evidence, rather than claiming access to its internal systems.

## Read the research

- [Event requirements and open questions](docs/hackathon-brief.md)
- [Video analysis with timestamps](docs/video-review.md)
- [Skills, plugins, and connection audit](docs/capability-audit.md)
- [Proposed custom app and OpenAI demo](docs/custom-workspace-proposal.md)
- [Implementation sequence and demo checks](docs/next-steps.md)
- [Verified Firecrawl access, prices, and current terms gate](docs/firecrawl-access.md)
- [OpenUI scaffold, actual server result, and Sites compatibility](docs/openui-evaluation.md)

Latest hosting direction: use Sites for the custom UI and its native D1 database, with existing Firecrawl for research/enrichment and Codex for the workflow. OpenUI is being evaluated as the generative UI layer. This supersedes the local-database hosting default in the initial proposal. The OpenUI scaffold has not been deployed to Sites. Apollo company enrichment, people search, and person/work-email enrichment have passed live access tests through Firecrawl.

## Proposed demo

Import a small account list, collect public buying signals, explain which OpenAI product use case fits, rank accounts with source-backed reasoning, and prepare a reviewed next action. Record outcomes in our own workspace.

The differentiator is **an explainable buying hypothesis and measurable experiment for each account**, rather than a bigger list of generated emails.

Local research files, downloaded speech models, private customer data, and secrets are excluded from version control. The supplied video stays local.
