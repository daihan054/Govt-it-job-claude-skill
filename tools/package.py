#!/usr/bin/env python3
"""Zip the skill for claude.ai upload:  python3 tools/package.py  ->  dist/govt-it-exam-prep.zip"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "plugins" / "govt-it-exam-prep" / "skills" / "govt-it-exam-prep"
OUT = ROOT / "dist" / "govt-it-exam-prep.zip"

OUT.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for f in sorted(SKILL.rglob("*")):
        if f.is_file() and "__pycache__" not in f.parts and f.name != ".DS_Store":
            z.write(f, f.relative_to(SKILL.parent))
print(f"{OUT} ({OUT.stat().st_size / 1e6:.1f} MB)")
