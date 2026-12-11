# K-Stock Brief

An English-language Jekyll site about Korean equities, the KOSPI and K-industries.
Published at **https://kig2929kig.github.io/kstock-brief/**.

## What is here

```
_config.yml                 Site configuration (title, baseurl, plugins, AdSense client)
Gemfile                     Jekyll 4.3 + jekyll-seo-tag, jekyll-sitemap, jekyll-feed
index.html                  Home page (layout: home)
about.md  disclaimer.md     Static pages
market-basics.html          Section pages, one per category
semiconductors.html
k-industries.html
etfs.html
404.html
_data/categories.yml        The four sections, used by the nav, home page and post pills
_layouts/                   default, home, post, page, category
_includes/                  head, head/custom (AdSense), header, footer
_posts/                     Three launch articles, one per topic
assets/css/style.css        All styling (no theme dependency, no build step)
assets/images/              Infographics (PNG) and favicon
scripts/make_charts.py      Regenerates the three infographics from the data
scripts/validate_site.py    Static checks: front matter, links, images, categories
.github/workflows/pages.yml GitHub Pages build and deploy
ads.txt robots.txt          AdSense and crawler files
```

## Local preview

Requires Ruby 3.x and Bundler.

```bash
bundle install
bundle exec jekyll serve --baseurl ""
# http://127.0.0.1:4000/kstock-brief/ if you keep the baseurl
```
`bundle exec jekyll build` produces `_site/`.

## Writing rules

Every article follows the same rules, because they are the reason the site exists:

1. **A date on every figure.** Front matter carries `updated:`, and the byline prints
   "Figures checked …". Update it whenever numbers change.
2. **Primary sources.** Company releases and filings, Korea Exchange data, regulators,
   index providers, depositary banks. Secondary reporting is cited as such.
3. **The disclaimer is not optional.** `_layouts/post.html` prints a "Not financial advice"
   block at the end of every article, and `/disclaimer/` carries the full text.
4. **English only.** The validator fails on Korean characters.

Front matter for a new post:

```yaml
---
title: "…"
description: "…"            # 110–200 characters, used for SEO and cards
date: 2026-12-08 09:00:00 +0900
categories: [Semiconductors] # one of the four in _data/categories.yml
tags: [SK hynix, HBM]
permalink: /semiconductors/my-slug/
reading_time: 12
updated: 2026-12-08
image: /assets/images/my-chart.png
image_alt: "What the chart shows"
---
```

Figures inside a post: `<figure><img src="{{ '/assets/…' | relative_url }}" alt="…"><figcaption>…</figcaption></figure>`.
Links: `[text]({{ '/path/' | relative_url }})` so the `/kstock-brief` base path is preserved.

## Charts

```bash
python3 scripts/make_charts.py   # needs matplotlib and Pillow
```

Outputs `assets/images/korea-access-routes.png`, `korea-memory-duopoly.png` and
`korea-defense-shipbuilding.png`. Edit the data in the script, not the PNG.

The later briefs have their own one-off scripts, each with the figures it draws and the
sources for them written at the top: `make_chart_dec9.py`, `make_chart_battery.py`,
`make_chart_won.py` and `make_chart_sidecar.py` (12 December 2026, the sidecar and circuit
breaker infographic).

## Validation

```bash
python3 scripts/validate_site.py
```

No Ruby is required. It checks YAML front matter, permalinks, duplicate routes, unresolved
Liquid/`relative_url` references, broken internal links, missing images, unknown categories,
Liquid delimiter balance, the AdSense tag, the per-article disclaimer and the Pages workflow.
GitHub Actions performs the real Jekyll build on push.

## Deployment

The site is published from the `main` branch by GitHub Pages' built-in Jekyll build
(Settings → Pages → Source: **Deploy from a branch** → `main` / `(root)`). The `Gemfile` uses
the `github-pages` gem, so the versions used locally match the ones GitHub runs.

An Actions pipeline (`.github/workflows/pages.yml`) is the alternative, but the GitHub App that
maintains this repository is not permitted to create workflow files. If you want Actions later,
add the workflow from the repository's **Actions** tab (the "Jekyll" starter is equivalent) and
switch Settings → Pages → Source to **GitHub Actions**. The workflow simply builds with
Bundler and deploys the artifact with `actions/deploy-pages`.

AdSense: the site carries the account's auto-ads script (`ca-pub-4538805184582747`) and an
`ads.txt`. If ads do not appear on the new path, check that the site is listed in the AdSense
account under **Sites**.

## Editorial scope

Information and education only. No recommendations, price targets or managed portfolios.
