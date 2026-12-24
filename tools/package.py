#!/usr/bin/env python3
"""Zip the skill for upload:  python3 tools/package.py

  dist/govt-it-exam-prep.zip          claude.ai: the skill folder is the zip's root (govt-it-exam-prep/SKILL.md)
  dist/govt-it-exam-prep-gemini.zip   Gemini app: SKILL.md sits directly at the zip's first level
"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "govt-it-exam-prep"
FILES = [f for f in sorted(SKILL.rglob("*"))
         if f.is_file() and "__pycache__" not in f.parts and f.suffix != ".pyc" and f.name != ".DS_Store"]

for name, base in (("govt-it-exam-prep.zip", SKILL.parent), ("govt-it-exam-prep-gemini.zip", SKILL)):
    out = ROOT / "dist" / name
    out.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for f in FILES:
            z.write(f, f.relative_to(base))
    print(f"{out} ({out.stat().st_size / 1e6:.1f} MB, {len(FILES)} files)")
