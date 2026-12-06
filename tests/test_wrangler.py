"""wrangler.toml serves the same prebuilt site/ as render.yaml, with the same security headers."""

import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = tomllib.loads((ROOT / "wrangler.toml").read_text("utf-8"))
BLUEPRINT = (ROOT / "render.yaml").read_text("utf-8")


def test_serves_the_prebuilt_site():
    assert CONFIG["name"] == "repowatch-site"
    assert CONFIG["assets"]["directory"] == "./site"
    assert "main" not in CONFIG, "static assets only: no Worker script"


def test_clean_urls_like_render():
    # auto-trailing-slash serves /<page> from site/<page>.html, which render.yaml does with rewrites.
    assert CONFIG["assets"]["html_handling"] == "auto-trailing-slash"
    for page in (ROOT / "site").glob("*.html"):
        if page.stem != "index":
            assert f"source: /{page.stem}\n" in BLUEPRINT


def test_headers_match_render():
    render = dict(re.findall(r"name: (\S+)\n\s+value: (.+)", BLUEPRINT))
    lines = (ROOT / "site" / "_headers").read_text("utf-8").splitlines()
    assert lines[0] == "/*"
    cloudflare = dict(line.strip().split(": ", 1) for line in lines[1:] if line.strip())
    assert cloudflare == render
