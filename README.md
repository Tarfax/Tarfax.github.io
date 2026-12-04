# Mikael Cedergren — portfolio

A custom, responsive portfolio for GitHub Pages. Plain HTML, CSS and JavaScript; no npm dependencies or framework required. All gameplay clips, thumbnails and the existing CV are stored locally.

## Preview locally

From this folder, run `python -m http.server 8000 --bind 127.0.0.1`, then open http://127.0.0.1:8000. Stop with Ctrl+C.

## Editing

Edit homepage copy and layout in `scripts/layout.py`, and project content in `scripts/build.py`, then run `python scripts/build.py`. Technical breakdown content lives in `scripts/breakdowns.py`; professional work lives in `scripts/professional.py`. Styling lives in `styles.css`. Run `python scripts/check.py` to validate local links and assets. Generated HTML is committed too, so the site can also be opened directly in a browser.

## Publish on GitHub

1. Create a repository named `Tarfax.github.io` for the account homepage, or choose any repository name for a project site.
2. Push this folder to its `main` branch.
3. In the repository, open Settings → Pages and choose GitHub Actions as the source.
4. Run the Deploy portfolio workflow (or push a commit). It publishes only the public site files, excluding migration scripts and the source archive.

All internal URLs are relative and support both account and project sites. No domain changes have been made.

## Content to review before publication

- Career history and the CV download now use the supplied CV dated 2026-10-12. Professional roles, responsibilities and employment dates are sourced from it. Yolings details come from yolings.com/about. Teaching and Futuregames end dates are not inferred from the older open-ended CV wording.
- The older “Available for work” claim is intentionally omitted until confirmed.
- The public contact email is `lostmike@gmail.com`, taken from the visible portfolio.
- Pretty Shore’s old play link pointed to Core Control. It has been omitted instead of guessing a replacement.
- Professional artwork comes from the official Steam listings; Yolings artwork comes from its official website. Source pages and asset provenance are archived locally. The two studio projects are described as professional contributions, without claiming both are released.
- Project case studies are rewritten summaries with original team attribution. The original six pages are preserved in `source-archive/` (ignored by Git). Pretty Shore, Gummy Factory and Core Control include edited technical reasoning, 16 restored demonstration clips and five original diagrams/tool screenshots. Extra examples use expandable sections. Inline code widgets and audio samples are not reproduced; code links remain available.
- `scripts/migrate.py` downloads the original six pages, four gameplay clips and the existing CV. It does not need to run to build or publish.
- Typography uses Google Fonts with system fallbacks. Gameplay media is bundled and does not depend on Wix at runtime.

## Asset provenance

Original public portfolio: https://tarfax.wixsite.com/home. Gameplay and imagery belong to their respective project teams; credits appear on each project page. Downloads and original media URLs are recorded in `source-archive/media-sources.json` locally. No license granting third-party reuse is implied.

## Yolings design case study

The Yolings homepage feature links to `projects/yolings.html`. Edit its case study in `scripts/yolings_case_study.py`, then rebuild. It covers ability rules, level design, playtesting, interaction feedback and development tools, with nine local gameplay clips. Local archives and temporary review files are excluded from Git.
