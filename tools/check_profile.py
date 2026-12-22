#!/usr/bin/env python3
"""Structural checks for the jerungpyro profile README, its SVG assets and workflow.

Offline by default. Pass --links to also HTTP-check every URL in README.md.
Stdlib only, so it runs anywhere Python 3 does.
"""
import re
import sys
import pathlib
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
SVG = "{http://www.w3.org/2000/svg}"

sys.path.insert(0, str(ROOT / "tools"))
from build_assets import PALETTE  # noqa: E402  one palette, defined where the SVGs are built

BANNED_FRAMING = ["student", "final-year", "netcentric", "coursework", "academic"]
BANNED_REPOS = ["OOP-ASSIGNMENTS", "CPP-ASSIGNMENTS", "ICPROM-25", "tictactoe"]

REQUIRED_LINKS = [
    "https://www.linkedin.com/in/badrulakasyah",
    "https://www.instagram.com/badrul_38",
    "mailto:bakasyah@gmail.com",
    "https://github.com/jerungpyro/RESQ",
    "https://github.com/jerungpyro/foodtruck_finder",
    "https://github.com/jerungpyro/Task-Manager-Dart-Laravel",
    "https://github.com/jerungpyro/task-manager-api-latest",
    "https://github.com/jerungpyro/crypto_value_tracker",
    "https://github.com/jerungpyro/ev_charger_finder",
    "https://github.com/jerungpyro/Dividend-Calc-App",
    "https://github.com/jerungpyro/jerungpyro.github.io",
]

failures = []


def fail(msg):
    failures.append(msg)


def check_assets():
    """Every SVG in assets/: self-contained, on palette, titled, motion that can be turned off."""
    svgs = sorted((ROOT / "assets").glob("*.svg"))
    names = {p.name for p in svgs}
    for needed in ("hero.svg", "stack.svg"):
        if needed not in names:
            fail(f"assets/{needed} is missing; run tools/build_assets.py")

    for path in svgs:
        name = f"assets/{path.name}"
        raw = path.read_text(encoding="utf-8")
        try:
            root = ET.fromstring(raw)
        except ET.ParseError as exc:
            fail(f"{name} is not well-formed XML: {exc}")
            continue
        if root.tag != f"{SVG}svg":
            fail(f"{name} root element is not <svg>")

        # GitHub's image proxy drops scripts and outside references; the SVG must stand alone.
        if list(root.iter(f"{SVG}script")):
            fail(f"{name} contains <script>")
        if list(root.iter(f"{SVG}image")):
            fail(f"{name} embeds <image>; the assets must be pure vector")
        if list(root.iter(f"{SVG}foreignObject")):
            fail(f"{name} uses <foreignObject>")
        stripped = raw.replace("http://www.w3.org/2000/svg", "")
        if "http://" in stripped or "https://" in stripped or "@import" in raw:
            fail(f"{name} references something outside itself")

        if not [t for t in root.iter(f"{SVG}title") if (t.text or "").strip()]:
            fail(f"{name} has no <title>")

        if "@keyframes" in raw and "prefers-reduced-motion: reduce" not in raw:
            fail(f"{name} animates but has no prefers-reduced-motion block")

        used = set(m.upper() for m in re.findall(r"#[0-9A-Fa-f]{6}\b", raw))
        stray = used - set(PALETTE)
        if stray:
            fail(f"{name} uses off-palette colours: {sorted(stray)}")

    hero = ROOT / "assets" / "hero.svg"
    if hero.exists():
        raw = hero.read_text(encoding="utf-8")
        if "jerung" not in raw or "pyro" not in raw:
            fail("hero.svg is missing the jerungpyro name")
        if "@keyframes" not in raw:
            fail("hero.svg no longer animates")


def check_readme():
    path = ROOT / "README.md"
    if not path.exists():
        return fail("README.md is missing")
    raw = path.read_text(encoding="utf-8")
    low = raw.lower()

    for word in BANNED_FRAMING:
        if word in low:
            fail(f"README.md contains outdated framing: {word!r}")
    for repo in BANNED_REPOS:
        if repo.lower() in low:
            fail(f"README.md resurrects a dropped repo: {repo}")
    for link in REQUIRED_LINKS:
        if link not in raw:
            fail(f"README.md is missing required link: {link}")

    for asset in ("hero.svg", "stack.svg", "link-linkedin.svg", "link-instagram.svg", "link-email.svg"):
        if f'src="assets/{asset}"' not in raw:
            fail(f"README.md does not show assets/{asset}")
    for ref in re.findall(r'src="(assets/[^"]+)"', raw):
        if not (ROOT / ref).exists():
            fail(f"README.md shows {ref}, which does not exist")
    if "/jerungpyro/jerungpyro/output/snake.svg" not in raw:
        fail("README.md does not reference the snake output from the output branch")
    if "<details>" not in raw or "Deeper waters" not in raw:
        fail("README.md is missing the collapsed 'Deeper waters' section")
    if "Surfacing now" not in raw:
        fail("README.md is missing the 'Surfacing now' featured section")
    if "software engineer" not in low:
        fail("README.md is missing the software engineer role line")

    # Every <img> needs meaningful alt text.
    for tag in re.findall(r"<img\b[^>]*>", raw):
        alt = re.search(r'alt="([^"]*)"', tag)
        if not alt or not alt.group(1).strip():
            fail(f"<img> without alt text: {tag[:80]}")
        elif alt.group(1).strip().lower() in {"banner", "image", "img", "logo"}:
            fail(f"<img> alt text is not meaningful: {alt.group(1)!r}")

    # Markdown-image syntax must also carry alt text.
    for alt in re.findall(r"!\[([^\]]*)\]\(", raw):
        if not alt.strip():
            fail("markdown image with empty alt text")


def check_workflow():
    wf_dir = ROOT / ".github" / "workflows"
    files = []
    if wf_dir.exists():
        files = sorted(p.name for p in wf_dir.iterdir() if p.suffix in {".yml", ".yaml"})
    if files != ["snake.yml"]:
        return fail(f"expected exactly one workflow named snake.yml, found {files}")

    raw = (wf_dir / "snake.yml").read_text(encoding="utf-8")
    for needle, why in [
        ("Platane/snk@", "must pin the snk action"),
        ("target_branch: output", "must publish to the output branch"),
        ("workflow_dispatch", "must be manually runnable"),
        ("schedule", "must run on a cron schedule"),
        ("contents: write", "needs write permission to push the output branch"),
        ("color_snake=%23FF5A1F", "snake must be ember-coloured"),
    ]:
        if needle not in raw:
            fail(f"snake.yml {why} (missing {needle!r})")

    # Tabs are illegal in YAML indentation.
    for i, line in enumerate(raw.splitlines(), 1):
        if line.startswith("\t"):
            fail(f"snake.yml line {i} is indented with a tab")


def check_links():
    import urllib.request
    import urllib.error

    raw = (ROOT / "README.md").read_text(encoding="utf-8")
    urls = sorted(set(re.findall(r"https://[^\s\"')<>]+", raw)))
    for url in urls:
        req = urllib.request.Request(url, headers={"User-Agent": "profile-check"})
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                code = resp.status
        except urllib.error.HTTPError as exc:
            code = exc.code
        except Exception as exc:  # noqa: BLE001 - report and continue
            fail(f"{url} -> {type(exc).__name__}: {exc}")
            continue
        # LinkedIn answers every non-browser request with 999. The URL is fine;
        # only a 404 would tell us otherwise, and it never returns one.
        if code == 999 and "linkedin.com" in url:
            print(f"OK   {url} -> HTTP 999 (LinkedIn anti-bot, expected)")
        elif code == 404 and "output/snake.svg" in url:
            fail(f"{url} -> HTTP 404; run the 'generate snake' Action to populate it")
        elif code >= 400:
            fail(f"{url} -> HTTP {code}")
        else:
            print(f"OK   {url} -> HTTP {code}")


def main():
    check_assets()
    check_readme()
    check_workflow()
    if "--links" in sys.argv:
        check_links()

    if failures:
        for f in failures:
            print(f"FAIL: {f}")
        print(f"\n{len(failures)} check(s) failed.")
        return 1
    print("All checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
