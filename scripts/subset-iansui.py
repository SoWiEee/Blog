"""Subset Iansui to the characters this site uses.

Run after adding content with new CJK characters:
    pnpm fonts:iansui
Needs Python with fonttools and brotli (pip install fonttools brotli).
"""

from pathlib import Path

from fontTools import subset

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "fonts-src" / "Iansui-Regular.woff2"
TARGET = ROOT / "public" / "fonts" / "Iansui-Regular.woff2"
PATTERNS = ("src/**/*.md", "src/**/*.astro", "src/**/*.svelte", "src/**/*.ts", "public/*.md")
# Printable ASCII plus common CJK and full-width punctuation, so new text degrades gracefully.
BASE = "".join(map(chr, range(0x20, 0x7F))) + "，。、；：？！「」『』（）《》〈〉…—–·．～‘’“”"

chars = set(BASE)
for pattern in PATTERNS:
    for path in ROOT.glob(pattern):
        chars |= set(path.read_text(encoding="utf-8"))
chars = {c for c in chars if c.isprintable()}

options = subset.Options()
options.flavor = "woff2"
options.layout_features = ["*"]
font = subset.load_font(str(SOURCE), options)
subsetter = subset.Subsetter(options)
subsetter.populate(text="".join(sorted(chars)))
subsetter.subset(font)
subset.save_font(font, str(TARGET), options)

assert TARGET.stat().st_size < SOURCE.stat().st_size
print(f"{len(chars)} characters, {SOURCE.stat().st_size:,} -> {TARGET.stat().st_size:,} bytes")
