# README-MEMORY — SciVelyx Suite website

The memory of this repository: what it is, how it is built and published, what was decided and why, the state of
the branches, the security rules and what comes next. Read it after `CLAUDE.md`; `state.json` holds the same state
in machine-readable form, and `RESUME_CLAUDE_CODE.md` is the prompt to resume in a new session.

Every fact below was checked on the date in brackets (`git ls-remote`, the GitHub API's repository list, the Drive
connector, a local build). Update a fact only after checking it again.

**This repository is public.** It holds only what may be published: no source code of the applications, no Drive
identifiers, no registration documents, no e-mail addresses, no tokens. The private counterpart of this memory (with
the Drive links) lives in the owner's Google Drive, folder `CLAUDE-APPLICATIONS/scivelyx-suite/`, and in the
claude.ai Project **SciVelyx** (`claude/WEBSITE.md`).

## 1. What this repository is

The source and the publication of <https://laribeirojr.github.io/scivelyx/>, the one website of the **SciVelyx Suite**
(“Science in Motion. Data in Focus.”): a page per application, the user manuals (web pages and PDFs, English and
Portuguese) and the suite's FAQ. GitHub Pages publishes it from the `Pages` workflow on every push to `main`.

It plays the role that `laribeirojr/evidentia-site` plays for Evidentia (the company's reference site since
2026-12-17, owner's request “Retomada Auditável … Padrão Evidentia”). One difference, kept on purpose: Evidentia has a
private source repository whose `site/` is packed into the public one; SciVelyx's site has no private part, so this
repository is at once the source and the publication (`scripts/pack_publish.py` still checks that the public tree is
clean, see §5).

## 2. The suite around it [checked 2026-12-17]

| Repository | Visibility | What it holds | Last push |
|---|---|---|---|
| `laribeirojr/scivelyx` | public | this website | 2026-12-17 (stage 2, `c560e1b`) |
| `laribeirojr/scivelyx-graphs` / `-graphs-releases` | private | SciVelyx Graphs source / installers | 2026-11-17 / 2026-11-11 |
| `laribeirojr/scivelyx-md` / `-md-releases` | private | SciVelyx MD source / installers | 2026-11-17 / 2026-11-16 |
| `laribeirojr/scivelyx-dft` / `-dft-releases` | private | SciVelyx DFT source / installers | 2026-12-06 / 2026-12-05 |
| `laribeirojr/scivelyx-math` / `-math-releases` | private | SciVelyx Math source / installers | 2026-12-07 / 2026-11-20 |
| `laribeirojr/scivelyx-tex` | private | SciVelyx LaTeX (not on the site) | 2026-11-13 |

SciVelyx Notebook and SciVelyx iPlot have no repository: their source lives only in the owner's Drive (owner's
decision). Versions shown on the site (`site.toml`): Graphs 1.0.0rc8, MD 0.21.0, DFT 0.23.2,
Math 0.15.0, Notebook 0.10.0.

Where the rest lives: the suite's rules in `claude/SUITE.md` of the claude.ai Project **SciVelyx** (also
`docs/SUITE.md` of `scivelyx-graphs` and `scivelyx-math`); each application's state in its repository's
`docs/PROJECT_HANDBOOK.md` and in the Project (`claude/<APP>_HANDBOOK.md`); videos on
<https://www.youtube.com/@SciVelyxSuite> (uploaded by the owner).

## 3. Branches of this repository [checked 2026-12-17]

| Branch | Commit | What it is |
|---|---|---|
| `main` | `c560e1b` (2026-12-17) | the published site |
| `scivelyx` | `2160a6d` (2026-11-10) | an old line of the SciVelyx Studio site (1.0.0rc6), kept, never deleted |
| `site-antigo-2026-12-17` | `5c6a33b` (2026-12-17) | the site before the Evidentia-pattern restructuring (stage 1 included) |

Rules: history is never rewritten; a branch is never deleted; before a restructuring, the current `main` is kept in
a dated branch `site-antigo-AAAA-MM-DD`.

## 4. Architecture (Evidentia pattern since 2026-12-17)

See `README.md` for the full layout and the everyday commands; `state.json` → `architecture` for the short form.

- **Layout** (as `laribeirojr/evidentia-site`): `src/` is published (templates, `_partials/`, `assets/`,
  `downloads/*.pdf`), `guias/` holds the manuals' Markdown sources, `brand/` the unpublished brand files (fonts and
  logo of the Open Graph image), `scripts/` the build and its checks, `tools/` the importers of the manuals.
- **Generator:** `scripts/build_site.py` (Python; Markdown, Pillow) fills the templates with the partials and
  `site.toml`, renders the manuals, writes the guides page's cards (pages and size read from each PDF), and checks:
  no broken local link, images with their true size, valid JSON-LD, no third-party request, size budget, EN/PT
  twins, no unfilled placeholder, no line of the confidentiality list.
- **Visual:** the Evidentia site's — dark by default whatever the system theme, system font (no font files), cyan
  `#0bbaf4` on navy, flat cards, centred hero with radial glow and the program below, header links on a second row
  on small screens.
- **Pages:** home, one page per application, `guides/` (the Evidentia "guias" page: the five PDF manuals with links
  to the web manuals and the video channel), the web manuals under `/<app>/docs/`, `404.html`; Portuguese under
  `pt-br/`.
- **Manuals in PDF:** `scripts/build_manual.py <app> [en|pt-br]` (pandoc + XeLaTeX); committed in `src/downloads/`,
  published at `/downloads/`.
- **Routes the applications rely on** (their Help menus open them): `/<app>/`, `/<app>/docs/…`,
  `/downloads/SciVelyx-<App>-Manual-<lang>.pdf`, and the same under `/pt-br/`. Never move them.
- **Publication:** `.github/workflows/pages.yml` → GitHub Pages (Settings → Pages → Source: GitHub Actions).
- **Difference from Evidentia kept on purpose:** two languages (Evidentia is Portuguese only) and the web manuals
  (Evidentia publishes PDFs only); both are needed by the applications' Help menus.

## 5. Security and confidentiality rules

1. **Never in this repository, its commits or its logs:** source code of any SciVelyx application; installers; the
   registration documents (NUPITEC/INPI forms, signed PDFs, source zips sent for registration); e-mail addresses;
   tokens or passwords; Drive identifiers or private Drive links; coverage percentages against the reference
   programs (internal, owner 2026-12-07).
2. **Confidentiality list:** `scripts/banned.txt` (one regular expression per line) is **outside git**
   (`.gitignore`). When present, the build fails on any match in the published pages; when absent, the build says
   SKIP. Keep a copy in the Drive's governance folder.
3. **Screenshots** come from the real programs; invented data is labelled ILLUSTRATIVE.
4. **Drive mirror:** only the site's source and this memory go to `CLAUDE-APPLICATIONS/scivelyx-suite/`. The
   `NUPITEC/` folder and the applications' source folders are never copied anywhere public.
5. **Pushing:** only to `https://github.com/laribeirojr/scivelyx`; check `git remote -v` first (the development
   environment can reset `origin`).

## 6. Decisions (dated; never delete a line — add a new one that supersedes)

| Date | Decision | Who |
|---|---|---|
| 2026-11-09 | One website for the whole suite, never one site per application; design adapted from the MDraft site (MIT) | owner |
| 2026-11-10 | Site in English and Portuguese; program, code and repository documents in English | owner |
| 2026-11-16 | Each application independent; the site links them, nothing is shared at run time | owner |
| 2026-12-07 | Coverage against the reference programs is internal: no percentages on public pages | owner |
| 2026-12-11 | All finished applications on the site, with the software-registration section | owner (“atualize o site para todas as aplicações … e com o registro NUPITEC”) |
| 2026-12-11 | DFT, Math and Notebook pages in the model of the Graphs and MD pages, with real screenshots and manuals (web and PDF) | owner |
| 2026-12-17 | The Evidentia site (`laribeirojr/evidentia-site`) is the company's pattern; SciVelyx's site is restructured after it, in two stages (governance first, then the site) | owner |
| 2026-12-17 | This public repository is both source and publication (the site has no private part); `links.drive` stays empty here and is filled in the Drive mirror's copy | Claude, within the mission |
| 2026-12-17 | The routes the applications open, the two languages and the web manuals are kept in the restructuring | Claude, within the mission |

## 7. Change log of the site

- 2026-11-09 … 11-17: SciVelyx Graphs and SciVelyx MD pages and manuals; Mio chapters.
- 2026-12-11 `74c4b93`, `8cb1a8b`, `ac6e9ea`: DFT, Math and Notebook pages and manuals; registration section.
- 2026-12-17 `5c6a33b`: stage 1 — this memory, the confidentiality list check, `check_routes.py`, `pack_publish.py`;
  Drive mirror `CLAUDE-APPLICATIONS/scivelyx-suite/`.
- 2026-12-17 `c560e1b`: stage 2 — the site in the Evidentia pattern (layout, visual, guides page); the previous site
  in `site-antigo-2026-12-17`. The first Pages run failed at the deploy step (GitHub found no artifact, a transient
  error); its re-run passed. Published routes checked on 2026-12-22.

## 8. Next steps and how to validate them

See `state.json` → `pending`. A change is done when: `python scripts/build_site.py` passes every check; the routes of
§4 answer 200 on a local server (`python scripts/build_site.py --serve` and `python scripts/check_routes.py`); the
Pages workflow run is green; the published routes answer; this file, `state.json` and `RESUME_CLAUDE_CODE.md` say what
changed; and the Drive mirror and the Project's `claude/WEBSITE.md` are updated.
