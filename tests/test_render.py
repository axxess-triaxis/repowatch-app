"""render.yaml serves site/ the way vercel.json's cleanUrls did: /<page> for every site/<page>.html."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BLUEPRINT = (ROOT / "render.yaml").read_text(encoding="utf-8")


def test_publishes_the_prebuilt_site():
    assert re.search(r"^\s+staticPublishPath: site$", BLUEPRINT, re.M)
    assert re.search(r"^\s+runtime: static$", BLUEPRINT, re.M)
    assert (ROOT / "site" / "index.html").is_file()


def test_every_page_has_a_clean_url_rewrite():
    rewrites = dict(re.findall(r"source: (/\S+)\n\s+destination: (/\S+)", BLUEPRINT))
    pages = sorted(p.stem for p in (ROOT / "site").glob("*.html") if p.stem != "index")
    assert pages, "site/ has no pages besides index.html"
    for page in pages:
        assert rewrites.get(f"/{page}") == f"/{page}.html", page


def test_internal_links_resolve():
    rewrites = dict(re.findall(r"source: (/\S+)\n\s+destination: (/\S+)", BLUEPRINT))
    for html in (ROOT / "site").glob("*.html"):
        for href in re.findall(r'href="(/[^"#]*)"', html.read_text(encoding="utf-8")):
            target = rewrites.get(href, href)
            path = ROOT / "site" / (target.lstrip("/") or "index.html")
            assert path.is_file(), f"{html.name}: {href}"
