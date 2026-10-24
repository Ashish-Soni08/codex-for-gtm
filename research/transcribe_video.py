"""Local-only research helper; requires faster-whisper. Outputs are gitignored."""
import json
import sys
from pathlib import Path

from faster_whisper import WhisperModel

source = Path(sys.argv[1])
out = Path(__file__).parent / "local"
out.mkdir(exist_ok=True)
model = WhisperModel("base.en", device="cpu", compute_type="int8", download_root=str(out / "models"))
segments, info = model.transcribe(str(source), beam_size=5)
rows = []
for segment in segments:
    row = {"start": round(segment.start, 2), "end": round(segment.end, 2), "text": segment.text.strip()}
    rows.append(row)
    print(f"[{segment.start:06.1f}-{segment.end:06.1f}] {segment.text.strip()}", flush=True)
(out / "video-transcript.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")
