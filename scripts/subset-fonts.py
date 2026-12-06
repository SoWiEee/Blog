"""Subset the CJK webfonts (Iansui, Cubic 11) to the characters this site uses.

Run after adding content with new CJK characters:
    pnpm fonts:subset
Needs Python with fonttools and brotli (pip install fonttools brotli).
"""

from pathlib import Path

from fontTools import subset

ROOT = Path(__file__).resolve().parent.parent
FONTS = {
    "Iansui-Regular.woff2": "Iansui-Regular.woff2",
    "Cubic_11.woff2": "Cubic11.woff2",
}
PATTERNS = ("src/**/*.md", "src/**/*.astro", "src/**/*.svelte", "src/**/*.ts", "public/*.md")
# Printable ASCII plus common CJK and full-width punctuation, so new text degrades gracefully.
BASE = "".join(map(chr, range(0x20, 0x7F))) + "，。、；：？！「」『』（）《》〈〉…—–·．～‘’“”"

chars = set(BASE)
for pattern in PATTERNS:
    for path in ROOT.glob(pattern):
        chars |= set(path.read_text(encoding="utf-8"))
chars = {c for c in chars if c.isprintable()}

text = "".join(sorted(chars))
for source_name, target_name in FONTS.items():
    source = ROOT / "fonts-src" / source_name
    target = ROOT / "public" / "fonts" / target_name
    options = subset.Options()
    options.flavor = "woff2"
    options.layout_features = ["*"]
    font = subset.load_font(str(source), options)
    subsetter = subset.Subsetter(options)
    subsetter.populate(text=text)
    subsetter.subset(font)
    subset.save_font(font, str(target), options)
    assert target.stat().st_size < source.stat().st_size
    print(f"{target_name}: {len(chars)} characters, {source.stat().st_size:,} -> {target.stat().st_size:,} bytes")
