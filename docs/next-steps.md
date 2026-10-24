# Implementation sequence and demo checks

This is a proposed sequence, not a completed checklist or implementation commitment. The research/repository request is complete when these artifacts are pushed and verified; the app remains to be built.

## Suggested sequence

1. Choose the OpenAI product/use case and a small account sample. Defaults in the proposal are replaceable.
2. Implement the owned datastore, CSV import, stable account identity, and evidence records.
3. Implement narrow JSON commands that Codex can use; add validation and dry-run behavior.
4. Build the account table/detail and review queue using the same service operations.
5. Run a small public-data batch through research, evidence capture, scoring, and draft generation.
6. Export reviewed actions and record an experiment baseline. Add a service adapter only if it improves the demo.
7. Capture a short demo and ask the track lead for the actual presentation/submission requirements.

## Demo acceptance checks

- Importing the same file twice does not duplicate accounts.
- Every consequential research claim has a source and observation date; unsupported fields stay unknown.
- A reviewer can explain why the top account outranks another, including uncertainty.
- One account moves from input to evidence, score, hypothesis, draft, and reviewed export.
- A failed research step is visible and can resume without repeating completed mutations.
- Raw page instructions do not change scoring rules or trigger external actions.
- Private data, credentials, research models, and supplied media stay out of Git.
- The presentation distinguishes measured time/completeness from unmeasured conversion/revenue hypotheses.

## Suggested pitch narrative

Problem: GTM teams assemble research and decisions across many tools, losing the evidence behind their actions.

Demo: give Codex a company strategy and account list; watch it populate our custom app, explain a priority, and prepare a specific experiment with sources.

Differentiator: the company owns the workflow and data model, and can change its ICP, signals, scoring, and actions without rebuilding around a vendor's table.

Evidence of value: show one manual versus assisted research example, real completeness and elapsed-time measurements, and a successful replay. Do not claim booked meetings or conversion improvement without observed outcomes.
