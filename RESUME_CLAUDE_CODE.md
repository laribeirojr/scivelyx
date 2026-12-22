# Resume the SciVelyx website in Claude Code

Paste the block below into a new Claude Code session (or a chat of the claude.ai Project **SciVelyx**) to resume the
website without losing context. It works from any computer: everything it needs is in this repository, in the
Project and in the Drive mirror.

```text
Resume the SciVelyx Suite website.

1. Clone https://github.com/laribeirojr/scivelyx (public) and read, in order: CLAUDE.md, README-MEMORY.md,
   state.json, README.md. In the claude.ai Project "SciVelyx" read claude/WEBSITE.md and claude/SUITE.md; if they are
   newer than the repository's memory, they win.
2. Check the state before acting: `git ls-remote --heads origin` against state.json → branches; `site.toml` against
   state.json → applications; the last run of the Pages workflow.
3. Put the confidentiality list in place: copy banned.txt from the Drive folder
   CLAUDE-APPLICATIONS/scivelyx-suite/00-governanca/ to scripts/banned.txt (it is outside git).
4. Build and check: `pip install -r requirements.txt`, `python scripts/build_site.py` (all checks must pass),
   `python scripts/check_routes.py` (every route 200).
5. Continue with state.json → pending, in order, telling the owner (Luiz, in Portuguese) what you will do.
6. After each change: commit (attribution lines of the session), push to laribeirojr/scivelyx only, check the Pages
   run, then update README-MEMORY.md (§6 decisions, §7 log, §8 next), state.json, this file if the procedure changed,
   the Drive mirror (00-COMECE-AQUI.md, 00-governanca/) and claude/WEBSITE.md in the Project.

Never: commit application source, installers, NUPITEC/INPI documents, e-mail addresses, tokens, Drive identifiers or
coverage percentages; rewrite history; delete a branch; move the routes the applications open
(/<app>/, /<app>/docs/…, /downloads/*.pdf and /pt-br/…).
```

## What a session needs

| Need | Where |
|---|---|
| Python 3.11+ with `markdown` and `Pillow` | `requirements.txt` |
| PDF manuals | pandoc and XeLaTeX with TeX Gyre Pagella and DejaVu (`scripts/build_manual.py`) |
| Screenshots of DFT and Math | their private repositories (`tools/import_guides.py`, writes `src/assets/` and `guias/`) |
| Screenshots and manual of Notebook | its source zip from the owner's Drive (`tools/notebook_guide.py`) |
| Push rights | the owner's GitHub account `laribeirojr` |

## Where the state was on the last update

See `state.json` → `updated`, `stage`, `branches`, `checks` and `pending`.
