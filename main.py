import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

OUT_DIR.mkdir(parents=True, exist_ok=True)
shutil.copyfile(SRC, OUT_DIR / "entry.png")

# Guard against a truncated copy: the output must be byte-for-byte the
# committed image, so compare sizes and fail loudly if they differ.
DST = OUT_DIR / "entry.png"
if DST.stat().st_size != SRC.stat().st_size:
    raise SystemExit("entry.png copy size mismatch")
