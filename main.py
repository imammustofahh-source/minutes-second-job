"""Office joke entry: the minutes are a second job."""

import os
from pathlib import Path

ENTRY = "Our meeting had so many action items that the minutes now qualify as a second job with worse lighting."
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
