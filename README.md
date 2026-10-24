# Codex for GTM

A custom GTM workspace built around Codex, for the DevDay Community Hackathon in Berlin on 24 October 2026.

**Direction:** own the application, data model, and workflows. No Clay, HubSpot, Salesforce, or other GTM platform is required. Clay is a workflow reference from the supplied video, not a dependency.

**Current state:** research and architecture proposal only. The repository does not yet contain a working GTM application. No customer systems have been connected or changed, and no outreach has been sent.

The user named **OpenAI** as the example company. We provisionally interpret this as designing a GTM workflow for OpenAI using public evidence, rather than claiming access to its internal systems.

## Read the research

- [Event requirements and open questions](docs/hackathon-brief.md)
- [Video analysis with timestamps](docs/video-review.md)
- [Skills, plugins, and connection audit](docs/capability-audit.md)
- [Proposed custom app and OpenAI demo](docs/custom-workspace-proposal.md)
- [Implementation sequence and demo checks](docs/next-steps.md)
- [Verified Firecrawl access, prices, and current terms gate](docs/firecrawl-access.md)

Latest hosting direction: use Sites for the custom UI and its native D1 database, with existing Firecrawl for research/enrichment and Codex for the workflow. This supersedes the local-database hosting default in the initial proposal. The app remains unbuilt. Apollo company enrichment, people search, and person/work-email enrichment have now passed live access tests through Firecrawl.

## Proposed demo

Import a small account list, collect public buying signals, explain which OpenAI product use case fits, rank accounts with source-backed reasoning, and prepare a reviewed next action. Record outcomes in our own workspace.

The differentiator is **an explainable buying hypothesis and measurable experiment for each account**, rather than a bigger list of generated emails.

Local research files, downloaded speech models, private customer data, and secrets are excluded from version control. The supplied video stays local.
