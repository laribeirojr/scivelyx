# The SciVelyx Suite website

Source of the website of the **SciVelyx Suite**: one site for every application of the suite —
SciVelyx Graphs, MD, DFT, Math and Notebook — with a page per application,
downloads that point to each application's releases repository, the FAQ and the user guides.

Published with GitHub Pages at **https://laribeirojr.github.io/scivelyx/** (see “Publishing” below). The page is static: plain HTML, one stylesheet, a small script for the theme switch and the
image viewer, no framework and no third-party request.


**Memory and resuming:** `CLAUDE.md`, `README-MEMORY.md`, `state.json` and `RESUME_CLAUDE_CODE.md` (since 2026-12-17).

## Layout (Evidentia pattern since 2026-12-17)

The same layout as the company's reference site, `laribeirojr/evidentia-site`: `src/` holds what is published,
`guias/` the sources of the manuals (not published as they are), `brand/` the brand files that are not published,
`scripts/` the build and its checks.

| Folder or file | What it holds |
|---|---|
| `src/` | page templates (`index.html`, `<app>/index.html`, `guides/index.html`, `404.html`, Portuguese twins under `src/pt-br/`), shared fragments (`_partials/`), `styles.css`, `site.js` |
| `src/assets/` | icons, Open Graph image, screenshots of the real programs (WebP; `img/`, `manual/` for Graphs, `md/`, `dft/`, `math/`, `notebook/`) |
| `src/downloads/` | the PDF manuals, published at `/downloads/` (the applications open these addresses) |
| `guias/` | the manuals' Markdown sources: `guias/<app>/*.md`, `guias/pt-br/<app>/*.md`; built into `/<app>/docs/…` and into the PDFs |
| `brand/` | brand files that are not published (fonts and logo used by `scripts/make_og.py`) |
| `scripts/build_site.py` | builds `_site/` and checks it: links, images and their sizes, JSON-LD, third-party requests, size budget, EN/PT twins, placeholders, the confidentiality list (`scripts/banned.txt`, outside git; SKIP without it) |
| `scripts/build_manual.py` | PDF manuals (`python scripts/build_manual.py <app> [en\|pt-br]`) |
| `scripts/check_routes.py` | every page, manual and application route answers 200 (local server, or `--base URL`) |
| `scripts/pack_publish.py` | `_publish/`: the public tree, refusing private files and confidential patterns |
| `scripts/make_og.py`, `scripts/take_screenshots.py` | Open Graph image; screenshots (needs the source repository) |
| `tools/` | bring the DFT and Math manuals from their repositories, write the Notebook manual, write the DFT/Math/Notebook pages |
| `site.toml` | address, version and release links of each application, order of each manual's pages |
| `.github/workflows/pages.yml` | builds and publishes on every push to `main` |

Visual (the Evidentia pattern): dark theme by default whatever the system theme (only the header button stores the
light theme), system font and no font files, cyan `#0bbaf4` highlights on navy depth, flat cards of 10 px radius,
centred hero with a radial glow and the program below, header links on a second row on small screens.

## Building locally

```bash
python -m pip install -r requirements.txt
python scripts/build_site.py            # builds _site/ and checks it
python scripts/build_site.py --serve    # … and serves it on http://localhost:8000/
```

The build fails on a broken local link, a missing image, an image whose `width`/`height` do not match the
file, invalid JSON-LD, a third-party script or stylesheet, an unfilled placeholder, or a page above the size
budget.

## Everyday changes

- **New release of SciVelyx Graphs or SciVelyx MD:** change `version` under `[apps.graphs]` or `[apps.md]` in
  `site.toml`.
- **Guide pages:** edit `guias/graphs/*.md`; the order of the pages is `guides.graphs` in `site.toml`.
  Images in guides use `![alt]({{ROOT}}assets/img/file.webp){: width="W" height="H" loading="lazy" }`.
- **New application:** add an `[apps.<name>]` table, its guide order under `[guides]`, its name in `APPS` of
  `scripts/build_site.py` and `scripts/build_manual.py`, a `NAV_<NAME>` table, a `src/<name>/index.html` page (and
  `src/pt-br/<name>/index.html`) in the `specs` of the build, and its guide folders `guias/<name>/` and
  `guias/pt-br/<name>/`. Pages of an application get `APP_*` values (version, release, issues) for the header
  button and the side bar of its manual.
- **Application finished, installers not published yet** (SciVelyx DFT, Math and Notebook since 2026-12-11): an
  `[apps.<name>]` table with only `version`. Its page keeps the download section of the Graphs/MD pages with
  “Installers next” in place of the buttons, the header's Download button and the manual's “Latest release” go to that
  section, and the application stays out of `version.json`. When the installers exist, add `release_url`,
  `releases_url` and `issues_url` and turn the platform cards into download buttons (see `src/md/index.html`).
- **Manuals of SciVelyx DFT and Math:** the pages come from `docs/guide/content` of their source repositories (Mio's
  index is built from the same text). Bring them again with `python tools/import_guides.py . ../scivelyx-dft ../scivelyx-math`: it copies the pages, converts the screenshots of `docs/screenshots` to
  WebP in `src/assets/<app>/`, puts each one at the end of the section it illustrates, leaves out development notes
  (version numbers in parentheses, clone instructions), and splits DFT's Analyses page in four. `install.md` and
  `faq.md` of both exist only here (`tools/extra_pages.py`); the three pages are written by `tools/make_app_pages2.py`. Then `python scripts/build_manual.py dft math`.
- **SciVelyx Notebook:** its source is only in Drive (no repository). Its manual (11 pages, EN and PT) is written for
  the website from the program by `python tools/notebook_guide.py . ../scivelyx-notebook`, which also converts its
  screenshots (`docs/screenshots` of the source, taken from the real window) to `src/assets/notebook/`.
- **Software registration (INPI, through Nupitec/CDT, UnB):** the `#registration` section of the home page lists the
  five applications as “Registration in progress”; change the line of an application when its registration number
  exists. Coverage percentages are internal: none on the site (removed from the MD page and guide on 2026-12-11).
- **Screenshots:** WebP in `src/assets/img/`, taken from the program in English.

## Two languages and the PDF manual

- English is at the root and Portuguese under `pt-br/` (`src/pt-br/…` pages, `guias/pt-br/graphs/*.md`), as on
  the MDraft site; the EN/PT links in the header and footer switch between the same page in each language. Partials
  can be overridden per language in `src/_partials/pt-br/`; the short interface strings are the `LANGS` table in
  `scripts/build_site.py`, which also checks that every English page has its Portuguese twin.
- `python scripts/build_manual.py [graphs|md] [en|pt-br]` turns the guide pages into PDF manuals in
  `src/downloads/` (`SciVelyx-Graphs-Manual-<lang>.pdf`, `SciVelyx-MD-Manual-<lang>.pdf`; needs pandoc and XeLaTeX
  with TeX Gyre Pagella and DejaVu). Rebuild them when a guide or its screenshots change, and commit the PDFs: the
  Pages workflow publishes them as they are.
- The manual screenshots in `src/assets/manual/` come from `tools/manual_shots.py` in the source repository of
  SciVelyx Graphs; those of SciVelyx MD in `src/assets/md/` from `tools/md_manual_shots.py SHOTS --site ../scivelyx`
  in the source repository of SciVelyx MD.

## Publishing (once)

1. Settings → **Pages** → Build and deployment → Source: **GitHub Actions**.
2. Push to `main` (or Actions → Pages → Run workflow). The address appears in the run and under
   Settings → Pages.

If the page shows this README instead of the site, the source is still “Deploy from a branch” (GitHub then renders the
README with Jekyll): switch it to **GitHub Actions** and run the workflow again.

The repository and the site are public. The downloads it points to stay in
the private `scivelyx-graphs-releases` repository during the testing phase, so only invited testers can
download.

## Credits

Visual pattern: the Evidentia site (`laribeirojr/evidentia-site`). The picture zoom and the FAQ components come from
the [MDraft website](https://bgeneto.github.io/MDraft/) by bgeneto (MIT License, `LICENSE-MDraft.txt`). The Open
Graph image uses EB Garamond (SIL Open Font License, `brand/fonts/`); the pages use the system font.
