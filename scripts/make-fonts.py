"""Turn the Manrope variable font into the WOFF file in ../fonts.

Usage (from the repo root): python scripts/make-fonts.py <path to Manrope-VF.ttf>
"""
import sys
from pathlib import Path
from fontTools.ttLib import TTFont

source = Path(sys.argv[1])
out = Path(__file__).resolve().parent.parent / "fonts"
out.mkdir(exist_ok=True)
font = TTFont(source)
font.flavor = "woff"
target = out / "manrope.woff"
font.save(target)
print(target.name, target.stat().st_size, "bytes")
