#!/usr/bin/env python3
"""Static checks for the K-Stock Brief Jekyll site.

There is no Ruby in this environment, so this script stands in for a local
`jekyll build` on the things that usually break a GitHub Pages deploy:
front matter, permalinks, Liquid references, internal links, images,
category names and the Pages workflow. GitHub Actions performs the real build.

Run:  python3 scripts/validate_site.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
BASEURL_DEFAULT = "/kstock-brief"

errors: list[str] = []
warnings: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def warn(msg: str) -> None:
    warnings.append(msg)


def read_front_matter(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {}, text
    parts = text.split("---", 2)
    if len(parts) < 3:
        raise ValueError(f"{path}: malformed front matter")
    meta = yaml.safe_load(parts[1]) or {}
    return meta, parts[2]


def main() -> int:
    config = yaml.safe_load((ROOT / "_config.yml").read_text(encoding="utf-8"))
    baseurl = config.get("baseurl", "")
    plugins = config.get("plugins", [])

    for required in (
        "title",
        "subtitle",
        "url",
        "baseurl",
        "description",
        "adsense_client",
    ):
        if not config.get(required):
            err(f"_config.yml: missing {required}")

    if config.get("url") != "https://kig2929kig.github.io":
        err("_config.yml: unexpected url")
    if baseurl != BASEURL_DEFAULT:
        err(f"_config.yml: baseurl should be {BASEURL_DEFAULT}, found {baseurl!r}")
    for plugin in ("jekyll-seo-tag", "jekyll-sitemap", "jekyll-feed"):
        if plugin not in plugins:
            err(f"_config.yml: plugin {plugin} not enabled")

    # ---------------------------------------------------------------- routes
    routes: dict[str, Path] = {}

    def add_route(url: str, path: Path, origin: str) -> None:
        if not url.startswith("/"):
            url = "/" + url
        if url in routes and routes[url] != path:
            err(f"duplicate URL {url}: {routes[url]} and {path} ({origin})")
        routes[url] = path

    pages = [p for p in ROOT.rglob("*.html") if "_site" not in p.parts and "vendor" not in p.parts]
    pages += [p for p in ROOT.rglob("*.md") if p.parts[0] not in {"scripts"} and "_site" not in p.parts]

    posts: list[tuple[Path, dict, str]] = []
    category_names = {c["name"] for c in yaml.safe_load((ROOT / "_data/categories.yml").read_text())}

    for path in sorted(set(pages)):
        meta, body = read_front_matter(path)
        rel = path.relative_to(ROOT)

        if "_posts" in path.parts:
            posts.append((path, meta, body))
            if not meta.get("permalink"):
                err(f"{rel}: post needs an explicit permalink")
                continue
            url = meta["permalink"]
            for key in ("title", "description", "date", "categories", "tags", "image", "reading_time", "updated"):
                if key not in meta:
                    err(f"{rel}: missing front matter key {key}")
            cats = meta.get("categories") or []
            if isinstance(cats, str):
                cats = [cats]
            if not cats:
                err(f"{rel}: no categories")
            for cat in cats:
                if cat not in category_names:
                    err(f"{rel}: unknown category {cat!r}")
            image = meta.get("image", "")
            if image and not (ROOT / image.lstrip("/")).exists():
                err(f"{rel}: image not found: {image}")
            if not meta.get("image_alt"):
                warn(f"{rel}: no image_alt")
        else:
            url = meta.get("permalink")
            if url is None:
                if path.name == "index.html":
                    url = "/"
                else:
                    url = "/" + str(rel.with_suffix("")).replace("index", "")
                    if path.suffix == ".html":
                        url += ".html"
            if isinstance(url, str):
                add_route(url, path, str(rel))

        if isinstance(meta.get("permalink"), str):
            add_route(meta["permalink"], path, str(rel))

    # generated / static files
    static = [
        "/feed.xml",
        "/sitemap.xml",
        "/robots.txt",
        "/ads.txt",
        "/assets/css/style.css",
        "/assets/images/favicon.svg",
    ]
    for s in static:
        if s.startswith("/assets/") and not (ROOT / s.lstrip("/")).exists():
            err(f"missing static file {s}")

    def route_exists(url: str) -> bool:
        url = url.split("#", 1)[0].split("?", 1)[0]
        if url.startswith(baseurl + "/"):
            url = url[len(baseurl):]
        elif url == baseurl:
            url = "/"
        if url in routes or url in static:
            return True
        candidate = ROOT / url.lstrip("/")
        if url.endswith("/"):
            return (candidate / "index.html").exists() or (candidate / "index.md").exists()
        return candidate.exists()

    # ------------------------------------------------------- liquid + links
    liquid_ref = re.compile(r"""\{\{\s*['"]([^'"]+)['"]\s*\|\s*(?:relative_url|absolute_url)\s*\}\}""")
    md_link = re.compile(r"\]\((/[^)\s]+)\)")
    md_link_liquid = re.compile(r"\]\(\{\{\s*['\"]([^'\"]+)['\"]\s*\|\s*relative_url\s*\}\}\)")
    html_attr = re.compile(r"""(?:href|src)=["']\{\{\s*['"]([^'"]+)['"]\s*\|\s*relative_url\s*\}\}["']""")
    absolute_site = re.compile(r"https://kig2929kig\.github\.io(?!/?kstock-brief)")

    all_text_files = [
        p for p in ROOT.rglob("*")
        if p.is_file() and p.suffix in {".md", ".html", ".xml", ".yml", ".css", ".txt"}
        and not any(part in {".git", "_site", "vendor", "scripts"} for part in p.parts)
    ]

    for path in sorted(all_text_files):
        rel = path.relative_to(ROOT)
        text = path.read_text(encoding="utf-8")

        if text.count("{%") != text.count("%}"):
            err(f"{rel}: unbalanced {{% %}} tags")
        if text.count("{{") != text.count("}}"):
            err(f"{rel}: unbalanced {{{{ }}}} tags")

        hangul = re.findall(r"[\uac00-\ud7a3]", text)
        if hangul:
            err(f"{rel}: contains {len(hangul)} Korean characters (site is English-only)")

        if rel.name != "README.md":
            targets = set(liquid_ref.findall(text)) | set(md_link_liquid.findall(text)) | set(html_attr.findall(text))
            for target in targets:
                if target.startswith("http"):
                    continue
                if not route_exists(target):
                    err(f"{rel}: unresolved internal reference {target}")

            for target in md_link.findall(text):
                if not route_exists(target):
                    err(f"{rel}: broken markdown link {target}")

        if rel.name != "_config.yml":
            for match in absolute_site.finditer(text):
                err(f"{rel}: absolute site URL without the /kstock-brief base path")

    # -------------------------------------------------------------- layouts
    for name in ("default", "home", "post", "page", "category"):
        layout_path = ROOT / f"_layouts/{name}.html"
        if not layout_path.exists():
            err(f"missing layout {name}")
            continue
        layout_text = layout_path.read_text()
        if not layout_text.startswith("---"):
            err(f"_layouts/{name}.html: missing front matter (layout will not be wrapped)")
        elif name != "default" and "layout: default" not in layout_text.split("---", 2)[1]:
            err(f"_layouts/{name}.html: does not declare layout: default")
    head = (ROOT / "_includes/head.html").read_text()
    if "{% seo %}" not in head:
        err("_includes/head.html: missing {% seo %}")
    if "{% feed_meta %}" not in head:
        err("_includes/head.html: missing {% feed_meta %}")
    custom = (ROOT / "_includes/head/custom.html").read_text()
    if config["adsense_client"] not in custom:
        err("_includes/head/custom.html: AdSense client missing")
    post_layout = (ROOT / "_layouts/post.html").read_text()
    if "Not financial advice" not in post_layout:
        err("_layouts/post.html: per-article disclaimer missing")

    # --------------------------------------------------------------- assets
    for image in (ROOT / "assets/images").glob("*.png"):
        try:
            with Image.open(image) as im:
                if im.width < 1000:
                    warn(f"{image.name}: only {im.width}px wide")
        except Exception as exc:  # pragma: no cover
            err(f"{image.name}: not a readable image ({exc})")

    # -------------------------------------------------------------- workflow
    workflow_path = ROOT / ".github/workflows/pages.yml"
    if not workflow_path.exists():
        warn("pages.yml: no Actions workflow in the repo (branch build is used)")
    else:
      try:
        workflow = yaml.safe_load(workflow_path.read_text())
        jobs = workflow.get("jobs", {})
        if "build" not in jobs or "deploy" not in jobs:
            err("pages.yml: needs build and deploy jobs")
        steps = jobs.get("build", {}).get("steps", [])
        actions = " ".join(str(step.get("uses", "")) for step in steps)
        for action in ("actions/checkout@v4", "ruby/setup-ruby@v1", "actions/configure-pages@v5",
                       "actions/upload-pages-artifact@v3"):
            if action not in actions:
                err(f"pages.yml: missing {action}")
      except Exception as exc:
        err(f"pages.yml: cannot parse ({exc})")

    ads = (ROOT / "ads.txt").read_text().strip().splitlines()
    if not ads or "pub-4538805184582747" not in ads[0] or "DIRECT" not in ads[0]:
        err("ads.txt: malformed")

    # ---------------------------------------------------------------- report
    print(f"pages/posts scanned: {len(routes)} routes, {len(posts)} posts")
    for path, meta, _ in posts:
        print(f"  post: {meta.get('permalink')}  ({len(meta.get('title',''))} char title)")
        if len(meta.get("title", "")) > 75:
            warn(f"{path.name}: title is {len(meta['title'])} characters")
        desc = meta.get("description", "")
        if not 110 <= len(desc) <= 200:
            warn(f"{path.name}: description is {len(desc)} characters")

    if warnings:
        print("\nWARNINGS")
        for w in warnings:
            print("  -", w)
    if errors:
        print("\nERRORS")
        for e in errors:
            print("  -", e)
        print(f"\n{len(errors)} error(s)")
        return 1
    print(f"\nOK — {len(warnings)} warning(s), no errors")
    return 0


if __name__ == "__main__":
    sys.exit(main())
