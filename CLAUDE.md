# Instructions for sessions in this repository (SciVelyx Suite website)

Read, in order: `RESUME_CLAUDE_CODE.md` (how to resume), `README-MEMORY.md` (architecture, decisions, security
rules), `state.json` (the checked state) and `README.md` (layout and commands). The suite's rules are in
`claude/SUITE.md` of the claude.ai Project **SciVelyx**; when the Project's `claude/WEBSITE.md` is newer than these
files, it wins and these files are brought up to date.

The essentials:

- Talk to the owner (Luiz) in Portuguese. The site is in English and Portuguese; code and repository documents in
  English.
- **This repository is public.** Never commit source code of the applications, installers, registration documents
  (NUPITEC/INPI), e-mail addresses, tokens, Drive identifiers, or coverage percentages. `scripts/banned.txt` (outside
  git) lists confidential patterns; keep it in place when building.
- Never rewrite history and never delete a branch. Before a restructuring, keep `main` in a dated branch
  `site-antigo-AAAA-MM-DD`. Push only to `https://github.com/laribeirojr/scivelyx` (check `git remote -v`).
- Never move the routes the applications open from their Help menus: `/<app>/`, `/<app>/docs/…`,
  `/downloads/SciVelyx-<App>-Manual-<lang>.pdf`, and the same under `/pt-br/`.
- Screenshots come from the real programs; invented data is labelled ILLUSTRATIVE. Do not invent data to fill a page.
- Every change: `python scripts/build_site.py` (all checks pass), `python scripts/check_routes.py` (200 on a local
  server), commit with the session's attribution lines, push, check the Pages run, then update `README-MEMORY.md`
  (§6–§8), `state.json`, `RESUME_CLAUDE_CODE.md`, the Drive mirror (`CLAUDE-APPLICATIONS/scivelyx-suite/`) and the
  Project's `claude/WEBSITE.md`.
- Only one chat changes the website at a time (suite rule).
