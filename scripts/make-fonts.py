"""Turn the Inter OTF files into the WOFF files in ../fonts.

Usage (from the repo root): python -I scripts/make-fonts.py <folder holding Inter-Regular.otf and Inter-Bold.otf>
"""
import sys
from pathlib import Path
from fontTools.ttLib import TTFont

source = Path(sys.argv[1])
out = Path(__file__).resolve().parent.parent / "fonts"
out.mkdir(exist_ok=True)
for name in ("Inter-Regular", "Inter-Bold"):
    font = TTFont(source / f"{name}.otf")
    font.flavor = "woff"
    target = out / f"{name.lower()}.woff"
    font.save(target)
    print(target.name, target.stat().st_size, "bytes")
