"""Validate links within the catalog on every change."""
from pathlib import Path
import re
from xml.etree import ElementTree

ElementTree.parse("assets/vlb.svg")
for lang in ("README.md", "README.en.md"):
    text = Path(lang).read_text(encoding="utf8")
    if "assets/vlb.svg" not in text or "vlb-lens/releases" not in text:
        raise SystemExit(f"Incomplete catalog in {lang}")
for doc in Path(".").rglob("*.md"):
    if doc.name.endswith("-template.md"):
        continue
    for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf8")):
        if link.startswith(("https://", "#")):
            continue
        if not (doc.parent / link.split("#")[0]).is_file():
            raise SystemExit(f"Broken link in {doc}: {link}")
