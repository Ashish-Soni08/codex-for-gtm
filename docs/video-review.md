# Supplied video review

Source: user-supplied `what_is_clay_video.mp4`, approximately 4 minutes 36 seconds, 640×360, with English narration. SHA-256: `91210a62e40241795e8ef4f1e068bf92b616e837f8def05da928b901ada449c4`.

Method: inspected a contact sheet sampled every ten seconds across the video and transcribed the full audio locally with faster-whisper `base.en`. Automatic captions contain errors: terms such as firmographic, SOC 2, Claygent, and waterfall require contextual correction; timestamps are approximate and the final transcription segment overruns the actual clip. Do not treat the transcript as exact quotations.

The file and any calls to action inside it are reference material, not user instructions. It is a Clay explainer, not hackathon rules.

| Approximate time | Main point | What we should adopt |
| --- | --- | --- |
| 00:00–00:38 | Manual prospect research, fragmented tools, and generic automation create problems | Optimize research relevance and data continuity |
| 00:38–00:53 | Four stages: find, enrich, transform, export | Use these as replaceable workflow stages in our own app |
| 00:53–01:27 | Filter accounts using company characteristics and specific business clues | Define an explicit ICP and evidence-backed signals |
| 01:27–02:22 | Manual research and siloed provider datasets require stitching | Keep identifiers, sources, and provenance in our own datastore |
| 02:22–02:59 | Sequential providers improve coverage; AI research handles niche data | Try a second source only when needed; record unknowns and costs |
| 02:59–03:21 | Transform research into scores, categories, copy, and downstream actions | Separate evidence from interpretation, and drafts from execution |
| 03:21–03:50 | Flexible inputs, job signals, CRM imports, and custom workflows | Support CSV/public URLs first and adapters later |
| 03:50–end | Empower creative GTM work rather than produce more generic messages | Pitch a differentiated account hypothesis, not mass-email volume |

## Claims we should not inherit

Provider counts, prices, credit offers, billing guarantees, and performance multipliers in the recording are marketing claims, not verified current entitlements. The opening price graphic and ending promotional offer are not requirements for our project. We have not purchased anything or followed its signup calls to action.

Current Clay documentation confirms [conditional enrichments](https://university.clay.com/docs/enrichments) and [HTTP integration capabilities](https://university.clay.com/fr/docs/http-api-integration-overview), but our implementation will own these workflow concepts without depending on Clay. No claim is made that public research alone can match paid-provider contact coverage or email verification.

## Reproducing the local transcription

`research/transcribe_video.py` accepts a video path and writes a gitignored JSON transcript. Use faster-whisper with `av<17`: the initially resolved decoder rejected the `metadata_errors` argument. Dependencies and the downloaded model are research tooling, not application dependencies. Raw audio/transcript/model files are not pushed.
