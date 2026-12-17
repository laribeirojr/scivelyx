#!/usr/bin/env python3
"""Assemble the SciVelyx Suite website into ``_site/`` and check it.

The pages are static HTML in ``src/`` with a few shared fragments in ``src/_partials/``; the user guides are
Markdown in ``guias/`` (sources, not published) and become pages with the same header, navigation and footer.  The build fails on a
broken local link, a missing image, an image whose width/height attributes do not match the file, invalid
JSON-LD, a third-party resource, or a page above the size budget.

    python scripts/build_site.py            # build and check
    python scripts/build_site.py --serve    # … then serve _site/ on http://localhost:8000/

Environment (optional outside CI):
    SITE_ORIGIN     https://laribeirojr.github.io
    SITE_BASE_PATH  /scivelyx   (empty for a custom domain)
"""
from __future__ import annotations

import argparse
import datetime as _dt
import html
import json
import os
import re
import shutil
import sys
import tomllib
import zlib
from html.parser import HTMLParser
from pathlib import Path

import markdown
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "src"
CONTENT = ROOT / "guias"
OUT = ROOT / "_site"
CONFIG = tomllib.loads((ROOT / "site.toml").read_text(encoding="utf-8"))

ORIGIN = os.environ.get("SITE_ORIGIN", CONFIG["site"]["origin"]).rstrip("/")
BASE = os.environ.get("SITE_BASE_PATH", CONFIG["site"]["base_path"]).strip()
BASE = "" if BASE in ("", "/") else "/" + BASE.strip("/")
SITE_URL = f"{ORIGIN}{BASE}/"
PAGE_BUDGET = 400_000            # bytes of HTML + CSS + JS + images referenced by one page (lazy images excluded)

failures: list[str] = []


def confidentiality(pages: dict[str, str]) -> str:
    """No line of scripts/banned.txt (outside git; one regular expression per line) in any published page.

    Mirrors the Evidentia site's confidentiality list. Returns what was skipped ("" when the check ran)."""
    f = Path(__file__).resolve().parent / "banned.txt"
    pats = [l for l in (f.read_text(encoding="utf-8").splitlines() if f.is_file() else [])
            if l.strip() and not l.startswith("#")]
    if not pats:
        print("  SKIP  confidentiality list: scripts/banned.txt absent or empty")
        return "confidentiality list"
    for pat in pats:
        rx = re.compile(pat)
        hits = [dst for dst, text in pages.items() if rx.search(text)]
        check(not hits, f"confidential pattern {pat!r} absent" + (f" (found in {', '.join(hits[:3])})" if hits else ""))
    print(f"  PASS  confidentiality list: {len(pats)} pattern(s), {len(pages)} page(s)")
    return ""


def check(ok: bool, msg: str) -> bool:
    print(("  PASS  " if ok else "  FAIL  ") + msg)
    if not ok:
        failures.append(msg)
    return ok


LANGS = {
    "en": {"prefix": "", "html": "en", "locale": "en_US", "alt": "pt_BR", "pdf": "SciVelyx-{APP}-Manual-en.pdf",
           "T": {"SKIP": "Skip to content", "HOME_LABEL": "SciVelyx Suite home", "SECTIONS": "Sections",
                 "DOWNLOAD": "Download", "LIGHT": "Switch to light theme", "DARK": "Switch to dark theme",
                 "LANGUAGE": "Language", "GUIDE": "SciVelyx {APP} user manual", "DOWNLOADS": "Downloads",
                 "MANUAL_PDF": "User manual (PDF)", "STATUS": "Status", "LATEST": "Latest release", "REPORT": "Report a problem",
                 "PAGES": "Manual pages", "PREV": "Previous", "NEXT": "Next", "GUIDE_TITLE": "SciVelyx {APP} manual"}},
    "pt-br": {"prefix": "pt-br/", "html": "pt-BR", "locale": "pt_BR", "alt": "en_US",
              "pdf": "SciVelyx-{APP}-Manual-pt-br.pdf",
              "T": {"SKIP": "Pular para o conteúdo", "HOME_LABEL": "Início da SciVelyx Suite", "SECTIONS": "Seções",
                    "DOWNLOAD": "Baixar", "LIGHT": "Mudar para o tema claro", "DARK": "Mudar para o tema escuro",
                    "LANGUAGE": "Idioma", "GUIDE": "Manual do usuário do SciVelyx {APP}", "DOWNLOADS": "Downloads",
                    "MANUAL_PDF": "Manual do usuário (PDF)", "STATUS": "Situação", "LATEST": "Versão mais recente",
                    "REPORT": "Relatar um problema", "PAGES": "Páginas do manual", "PREV": "Anterior",
                    "NEXT": "Próxima", "GUIDE_TITLE": "Manual do SciVelyx {APP}"}},
}
# applications with a page and a manual: key in site.toml → name in titles and PDF file names
APPS = {"graphs": "Graphs", "md": "MD", "dft": "DFT", "math": "Math", "notebook": "Notebook"}
# the applications that have a manual (guide pages under content/); the others have a page only, for now
MANUAL_APPS = tuple(a for a in APPS if a in CONFIG["guides"])


def tr(lang: str, app: str = "graphs") -> dict:
    """The interface strings of a language for one application."""
    return {k: v.replace("{APP}", APPS[app]) for k, v in LANGS[lang]["T"].items()}


def manual_pdf(lang: str, app: str = "graphs") -> str:
    return LANGS[lang]["pdf"].replace("{APP}", APPS[app])
LANG = "en"                     # language of the page being filled (partials may have a translated copy)


def partial(name: str) -> str:
    own = SITE / "_partials" / LANG / f"{name}.html"
    if LANG != "en" and own.exists():
        return own.read_text(encoding="utf-8")
    return (SITE / "_partials" / f"{name}.html").read_text(encoding="utf-8")


def fill(text: str, values: dict) -> str:
    """{{> partial}} includes, then {{KEY}} values (repeated until stable, so partials may use values)."""
    for _ in range(4):
        text = re.sub(r"\{\{>\s*([\w-]+)\s*\}\}", lambda m: partial(m.group(1)), text)
        new = re.sub(r"\{\{([A-Z_]+)\}\}", lambda m: str(values.get(m.group(1), m.group(0))), text)
        if new == text:
            break
        text = new
    left = sorted(set(re.findall(r"\{\{[^}]+\}\}", text)))
    check(not left, f"no unfilled placeholder {left}" if left else "placeholders filled")
    return text


def common_values(rel_root: str, url_path: str, title: str, description: str, nav: str, lang: str = "en",
                  aroot: str | None = None, app: str = "graphs") -> dict:
    """``rel_root``: from the page to the root of its language; ``aroot``: to the site root (assets); ``app``: the
    application of the page (the download button, the manual and the report links of its header and side bar)."""
    graphs = CONFIG["apps"]["graphs"]
    md = CONFIG["apps"]["md"]
    cur = dict(CONFIG["apps"][app])
    released = "release_url" in cur
    if not released:            # not released yet: the download section of its page; problems to the suite's tracker
        cur.setdefault("release_url", f"{rel_root}{app}/#download")
        cur.setdefault("releases_url", f"{rel_root}{app}/#download")
        cur.setdefault("issues_url", graphs["issues_url"])
    L = LANGS[lang]
    aroot = rel_root if aroot is None else aroot
    tvals = {f"T_{k}": v for k, v in tr(lang, app).items()}
    T = tr(lang, app)
    if released:
        cta_href, cta_label = cur["release_url"], f'{T["DOWNLOAD"]} <span class="version">v{cur["version"]}</span>'
    else:
        cta_href, cta_label = f"{rel_root}{app}/#download", f'{T["DOWNLOAD"]} <span class="version">v{cur["version"]}</span>'
    return {
        **tvals, "APP_CTA_HREF": cta_href, "APP_CTA_LABEL": cta_label,
        "DFT_VERSION": CONFIG["apps"]["dft"]["version"], "MATH_VERSION": CONFIG["apps"]["math"]["version"],
        "NOTEBOOK_VERSION": CONFIG["apps"]["notebook"]["version"], "AROOT": aroot, "HTML_LANG": L["html"], "OG_LOCALE": L["locale"], "OG_LOCALE_ALT": L["alt"],
        "MANUAL_PDF": manual_pdf(lang, app), "GRAPHS_MANUAL_PDF": manual_pdf(lang, "graphs"),
        "MD_MANUAL_PDF": manual_pdf(lang, "md"), "DFT_MANUAL_PDF": manual_pdf(lang, "dft"),
        "MATH_MANUAL_PDF": manual_pdf(lang, "math"), "NOTEBOOK_MANUAL_PDF": manual_pdf(lang, "notebook"), "APP_SLUG": app, "APP_NAME": "SciVelyx " + APPS[app],
        "APP_VERSION": cur["version"], "APP_RELEASE_URL": cur["release_url"],
        "APP_RELEASES_URL": cur["releases_url"], "APP_ISSUES_URL": cur["issues_url"],
        "MD_VERSION": md["version"], "MD_RELEASE_URL": md["release_url"], "MD_RELEASES_URL": md["releases_url"],
        "MD_ISSUES_URL": md["issues_url"],
        "URL_EN": aroot + url_path or "./", "URL_PT": aroot + "pt-br/" + url_path,
        "CUR_EN": str(lang == "en").lower(), "CUR_PT": str(lang == "pt-br").lower(),
        "ABS_EN": SITE_URL + url_path, "ABS_PT": SITE_URL + "pt-br/" + url_path,
        "ROOT": rel_root, "SITE_URL": SITE_URL, "CANONICAL": SITE_URL + L["prefix"] + url_path,
        "TITLE": html.escape(title),
        "DESCRIPTION": html.escape(description), "OG_IMAGE": SITE_URL + "assets/og.png?v=2",
        "YEAR": str(_dt.date.today().year), "NAV": nav,
        "GRAPHS_VERSION": graphs["version"], "GRAPHS_RELEASE_URL": graphs["release_url"],
        "GRAPHS_RELEASES_URL": graphs["releases_url"], "GRAPHS_ISSUES_URL": graphs["issues_url"],
        "GRAPHS_YOUTUBE_URL": graphs.get("youtube_url", "https://www.youtube.com/@SciVelyxSuite"),
    }


# ------------------------------------------------------------------ navigation
def nav_links(items) -> str:
    return "\n".join(f'          <a href="{href}">{html.escape(label)}</a>' for label, href in items)


# the Evidentia header: a short row of links (registration and the applications list stay on the page and in the footer)
NAV_SUITE = {"en": [("Graphs", "graphs/"), ("MD", "md/"), ("DFT", "dft/"), ("Math", "math/"),
                    ("Notebook", "notebook/"), ("Guides", "guides/"), ("FAQ", "#faq")],
             "pt-br": [("Graphs", "graphs/"), ("MD", "md/"), ("DFT", "dft/"), ("Math", "math/"),
                       ("Notebook", "notebook/"), ("Guias", "guides/"), ("Perguntas", "#faq")]}
NAV_GUIDES = {lang: [(label, "../" + href) for label, href in items] for lang, items in NAV_SUITE.items()}
NAV_DFT = {"en": [("Inputs", "#inputs"), ("Analyses", "#analyses"), ("Runs", "#runs"), ("Mio", "#mio"),
                  ("Download", "#download"), ("Manual", "docs/")],
           "pt-br": [("Entradas", "#inputs"), ("Análises", "#analyses"), ("Execução", "#runs"), ("Mio", "#mio"),
                     ("Baixar", "#download"), ("Manual", "docs/")]}
NAV_MATH = {"en": [("Notebook", "#notebook"), ("Mathematics", "#mathematics"), ("Graphics", "#graphics"),
                   ("Xcos", "#xcos"), ("Mio", "#mio"), ("Download", "#download"), ("Manual", "docs/")],
            "pt-br": [("Caderno", "#notebook"), ("Matemática", "#mathematics"), ("Gráficos", "#graphics"),
                      ("Xcos", "#xcos"), ("Mio", "#mio"), ("Baixar", "#download"), ("Manual", "docs/")]}
NAV_NOTEBOOK = {"en": [("Sources", "#sources"), ("Mio", "#mio"), ("Studio", "#studio"), ("Audio", "#audio"),
                       ("Download", "#download"), ("Manual", "docs/")],
                "pt-br": [("Fontes", "#sources"), ("Mio", "#mio"), ("Studio", "#studio"), ("Áudio", "#audio"),
                          ("Baixar", "#download"), ("Manual", "docs/")]}
NAV_MD = {"en": [("Formats", "#formats"), ("Materials", "#materials"), ("Biomolecules", "#biomolecules"),
                 ("Pipeline", "#pipeline"), ("Scripts", "#scripts"), ("Download", "#download"), ("Manual", "docs/")],
          "pt-br": [("Formatos", "#formats"), ("Materiais", "#materials"), ("Biomoléculas", "#biomolecules"),
                    ("Pipeline", "#pipeline"), ("Scripts", "#scripts"), ("Baixar", "#download"),
                    ("Manual", "docs/")]}
NAV_GRAPHS = {"en": [("Editing", "#editing"), ("Analysis", "#analysis"), ("Migration", "#migration"),
                     ("Scripts", "#scripts"), ("Gallery", "#gallery"), ("Download", "#download"), ("Manual", "docs/")],
              "pt-br": [("Edição", "#editing"), ("Análise", "#analysis"), ("Migração", "#migration"),
                        ("Scripts", "#scripts"), ("Galeria", "#gallery"), ("Baixar", "#download"),
                        ("Manual", "docs/")]}


NAV_APP = {"graphs": NAV_GRAPHS, "md": NAV_MD, "dft": NAV_DFT, "math": NAV_MATH, "notebook": NAV_NOTEBOOK}


# ------------------------------------------------------------------ guides (Markdown)
def guides(lang: str = "en", app: str = "graphs") -> list[dict]:
    order = CONFIG["guides"][app]
    out = []
    base = CONTENT / app if lang == "en" else CONTENT / lang / app
    for slug in order:
        src = base / f"{slug}.md"
        if not check(src.exists(), f"{lang}: manual page {app}/{slug}.md exists"):
            src = CONTENT / app / f"{slug}.md"
        text = src.read_text(encoding="utf-8")
        m = re.match(r"^# (.+)$", text, re.M)
        out.append({"slug": slug, "title": m.group(1).strip() if m else slug, "text": text})
    return out


# ----------------------------------------------------------------------------------------------- guides page
# The Evidentia pattern's "guias" page: one card per PDF manual, pages and size read from the file at build time.
GUIDE_LEADS = {
    "graphs": {"en": "Publication figures, sheets, fitting and analysis, migration from Origin, SciDAVis and QtiPlot.",
               "pt-br": "Figuras de publicação, planilhas, ajustes e análises, migração do Origin, SciDAVis e QtiPlot."},
    "md": {"en": "Trajectories of materials and biomolecules, the modifier pipeline, representations, ReaxFF, movies.",
           "pt-br": "Trajetórias de materiais e biomoléculas, o pipeline de modificadores, representações, ReaxFF, filmes."},
    "dft": {"en": "Inputs and outputs of seven DFT codes, analyses, the codes' own tools, runs and Mio.",
            "pt-br": "Inputs e outputs de sete códigos DFT, análises, as ferramentas dos códigos, execução e a Mio."},
    "math": {"en": "Notebooks, symbolic and numerical mathematics, the three programs' functions, graphics, Xcos.",
             "pt-br": "Cadernos, matemática simbólica e numérica, as funções dos três programas, gráficos, Xcos."},
    "notebook": {"en": "Sources, cited search, Mio, the Studio, audio and video, the library and the local models.",
                 "pt-br": "Fontes, busca citada, a Mio, o Studio, áudio e vídeo, a biblioteca e os modelos locais."},
}
GUIDE_T = {"en": {"pdf": "Download the guide (PDF)", "web": "Read online", "pages": "pages", "chapters": "Chapters:"},
           "pt-br": {"pdf": "Baixar o guia (PDF)", "web": "Ler na web", "pages": "páginas", "chapters": "Capítulos:"}}
ICON_DOWNLOAD = ('<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
                 'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12"/>'
                 '<path d="m7 10 5 5 5-5"/><path d="M5 21h14"/></svg>')


def _inflate(raw: bytes) -> bytes:
    try:
        return zlib.decompressobj().decompress(raw)
    except zlib.error:
        return b""


def pdf_pages(path: Path) -> int:
    """Pages of a PDF without a new dependency (from the Evidentia site's build): counts the /Type /Page objects,
    also inside compressed object streams. 0 = not found: the card then leaves the count out."""
    data = path.read_bytes()
    chunks = [data] + [_inflate(m.group(1))
                       for m in re.finditer(rb"/Type\s*/ObjStm\b.*?stream\r?\n(.*?)endstream", data, re.S)]
    return sum(len(re.findall(rb"/Type\s*/Page(?![A-Za-z])", c)) for c in chunks)


def guide_cards(lang: str) -> str:
    T = GUIDE_T[lang]
    cards = []
    for app in MANUAL_APPS:
        pdf = SITE / "downloads" / manual_pdf(lang, app)
        if not check(pdf.is_file(), f"{lang}: {pdf.name} exists for the guides page"):
            continue
        n = pdf_pages(pdf)
        size = pdf.stat().st_size / 1e6
        size_s = f"{size:.1f}" if lang == "en" else f"{size:.1f}".replace(".", ",")
        meta = f"PDF · {n} {T['pages']} · {size_s} MB" if n else f"PDF · {size_s} MB"
        items = guides(lang, app)
        chapters = "".join(f"<li>{html.escape(g['title'])}</li>" for g in items[1:7])
        more = "<li>…</li>" if len(items) > 7 else ""
        ver = CONFIG["apps"][app]["version"]
        cards.append(f"""            <article class="guide-card">
              <span class="guide-icon">{ICON_DOWNLOAD}</span>
              <h3>SciVelyx {APPS[app]}</h3>
              <p class="meta">v{ver} · {meta}</p>
              <p>{html.escape(GUIDE_LEADS[app][lang])}</p>
              <p class="meta">{T['chapters']}</p>
              <ul>{chapters}{more}</ul>
              <div class="actions">
                <a class="btn btn-primary" href="{{{{AROOT}}}}downloads/{pdf.name}">{T['pdf']}</a>
                <a class="btn btn-ghost" href="{{{{ROOT}}}}{app}/docs/">{T['web']}</a>
              </div>
            </article>""")
    return "\n".join(cards)


def doc_nav(items, current: str, rel_root: str, app: str = "graphs") -> str:
    li = []
    for g in items:
        cur = ' aria-current="page"' if g["slug"] == current else ""
        href = f"{rel_root}{app}/docs/" + ("" if g["slug"] == "index" else f"{g['slug']}/")
        li.append(f'<li><a href="{href}"{cur}>{html.escape(g["title"])}</a></li>')
    return "\n".join(li)


def figures(body: str, aroot: str) -> str:
    """Markdown pictures: true width/height, lazy loading, and a picture alone in a paragraph becomes a
    <figure> whose caption is its alt text."""
    def img(m):
        tag = m.group(0)
        src = re.search(r'src="([^"]+)"', tag).group(1)
        if "width=" not in tag and src.startswith(aroot):
            f = SITE / src[len(aroot):]
            if f.exists():
                with Image.open(f) as pic:
                    w, h = pic.size
                tag = tag.replace("<img ", f'<img width="{w}" height="{h}" loading="lazy" ', 1)
        return tag
    body = re.sub(r"<img [^>]+>", img, body)
    return re.sub(r'<p>(<img [^>]*alt="([^"]*)"[^>]*>)</p>',
                  lambda m: f'<figure class="manual-figure">{m.group(1)}<figcaption>{m.group(2)}</figcaption></figure>',
                  body)


def render_guide(g: dict, items: list, k: int, lang: str = "en", app: str = "graphs") -> tuple[str, str]:
    L = LANGS[lang]
    depth = 2 if g["slug"] == "index" else 3
    rel = "../" * depth
    aroot = rel + ("../" if lang != "en" else "")
    url = f"{app}/docs/" + ("" if g["slug"] == "index" else f"{g['slug']}/")
    md = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "attr_list", "sane_lists"],
                           extension_configs={"toc": {"permalink": False}})
    body = md.convert(g["text"].replace("{{AROOT}}", aroot).replace("{{ROOT}}", rel)
                      .replace("{{MANUAL_PDF}}", manual_pdf(lang, app)))
    body = re.sub(r"\{\{([A-Z]+)_VERSION\}\}", lambda m: CONFIG["apps"][m.group(1).lower()]["version"], body)
    body = figures(body, aroot)
    first = re.search(r"\n\n([^#\n].+?)\n", g["text"])
    desc = re.sub(r"[*`\[\]]|\(.*?\)", "", first.group(1))[:180] if first else g["title"]
    prev_ = items[k - 1] if k > 0 else None
    next_ = items[k + 1] if k + 1 < len(items) else None

    def link(it, label):
        if it is None:
            return "<span></span>"
        href = f"{rel}{app}/docs/" + ("" if it["slug"] == "index" else f"{it['slug']}/")
        return f'<a class="text-link" href="{href}">{label}: {html.escape(it["title"])}</a>'
    T = tr(lang, app)
    page = fill(partial("doc"), {
        **common_values(rel, url, f"{g['title']} — {T['GUIDE_TITLE']}", desc,
                        nav_links([(lbl, f"{rel}{app}/{h}") for lbl, h in NAV_APP[app][lang]]), lang, aroot, app),
        "DOC_NAV": doc_nav(items, g["slug"], rel, app), "DOC_BODY": body,
        "DOC_PAGER": link(prev_, T["PREV"]) + link(next_, T["NEXT"])})
    return L["prefix"] + url + "index.html", page


# ------------------------------------------------------------------ checks
class Scan(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs, self.imgs, self.scripts, self.jsonld, self._json = [], [], [], [], None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "a" and a.get("href"):
            self.refs.append(a["href"])
        if tag == "link" and a.get("href") and a.get("rel") not in ("canonical", "alternate"):
            self.refs.append(a["href"])
            if a.get("rel") == "stylesheet" and a["href"].startswith("http"):
                self.scripts.append(a["href"])
        if tag == "img":
            self.imgs.append(a)
            if a.get("src"):
                self.refs.append(a["src"])
        if tag == "script":
            if a.get("src"):
                self.refs.append(a["src"])
                if a["src"].startswith("http"):
                    self.scripts.append(a["src"])
            if a.get("type") == "application/ld+json":
                self._json = []

    def handle_data(self, data):
        if self._json is not None:
            self._json.append(data)

    def handle_endtag(self, tag):
        if tag == "script" and self._json is not None:
            self.jsonld.append("".join(self._json))
            self._json = None


def validate(pages: dict[str, str]) -> None:
    ids = {}
    for rel, text in pages.items():
        ids[rel] = set(re.findall(r'\sid="([^"]+)"', text))
    for rel, text in pages.items():
        s = Scan()
        s.feed(text)
        here = (OUT / rel).parent
        broken = []
        for ref in s.refs:
            if not ref or ref.startswith(("http://", "https://", "mailto:")):
                continue
            path, _, frag = ref.partition("#")
            path = path.split("?")[0]
            if not path:
                if frag and frag not in ids[rel]:
                    broken.append(ref)
                continue
            target = (here / path).resolve()
            if target.is_dir():
                target = target / "index.html"
            if not target.exists():
                broken.append(ref)
            elif frag:
                key = str(target.relative_to(OUT.resolve()))
                if key in ids and frag not in ids[key]:
                    broken.append(ref)
        check(not broken, f"{rel}: local links resolve" + (f" — broken {broken}" if broken else ""))
        bad = []
        size = len(text.encode())
        for im in s.imgs:
            src = im.get("src", "")
            if not src:                              # the lightbox image gets its source from the script
                continue
            if src.startswith("http"):
                bad.append(f"{src} (remote)")
                continue
            f = (here / src.split("?")[0]).resolve()
            if not f.exists():
                continue
            if im.get("loading") != "lazy":
                size += f.stat().st_size
            if "width" not in im or "height" not in im:
                bad.append(f"{src} without width/height")
                continue
            with Image.open(f) as pic:
                if (int(im["width"]), int(im["height"])) != pic.size:
                    bad.append(f"{src} is {pic.size}, attributes say {im['width']}×{im['height']}")
            if not im.get("alt") and im.get("alt") != "":
                bad.append(f"{src} without alt")
        check(not bad, f"{rel}: images exist with true sizes and alt text" + (f" — {bad}" if bad else ""))
        check(not s.scripts, f"{rel}: no third-party script or stylesheet {s.scripts if s.scripts else ''}")
        for block in s.jsonld:
            try:
                json.loads(block)
                ok = True
            except json.JSONDecodeError:
                ok = False
            check(ok, f"{rel}: JSON-LD is valid JSON")
        for asset in ("styles.css", "site.js"):
            if asset in text:
                size += (OUT / asset).stat().st_size
        check(size <= PAGE_BUDGET, f"{rel}: {size / 1000:.0f} kB within the {PAGE_BUDGET // 1000} kB budget")


# ------------------------------------------------------------------ build
def build() -> int:
    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir()
    global LANG
    for item in SITE.iterdir():
        if item.name.startswith("_") or item.suffix == ".html" or item.name in LANGS:
            continue
        (shutil.copytree if item.is_dir() else shutil.copy2)(item, OUT / item.name)
    shutil.copy2(ROOT / "LICENSE-MDraft.txt", OUT / "assets" / "LICENSE-MDraft.txt")
    pages: dict[str, str] = {}
    specs = [
        ("index.html", "index.html", "./", "", {
            "en": ("SciVelyx Suite — scientific software from the measurement to the paper",
                   "SciVelyx Suite: SciVelyx Graphs for publication figures and data analysis, SciVelyx MD for "
                   "molecular dynamics, SciVelyx DFT for DFT inputs and outputs, SciVelyx Math for symbolic and "
                   "numerical mathematics and SciVelyx Notebook for research with your own sources. "
                   "Science in Motion. Data in Focus."),
            "pt-br": ("SciVelyx Suite — software científico da medida ao artigo",
                      "SciVelyx Suite: SciVelyx Graphs para figuras de publicação e análise de dados, SciVelyx MD "
                      "para dinâmica molecular, SciVelyx DFT para entradas e saídas de DFT, SciVelyx Math para "
                      "matemática simbólica e numérica e SciVelyx Notebook para pesquisar com as suas próprias "
                      "fontes. Science in Motion. Data in Focus.")}, NAV_SUITE),
        ("graphs/index.html", "graphs/index.html", "../", "graphs/", {
            "en": ("SciVelyx Graphs — scientific graphs and data analysis",
                   "Publication figures, curve fitting, peak analysis, spectroscopy, statistics, matrices and Python "
                   "scripts, with project migration from Origin, SciDAVis and QtiPlot. Windows, macOS and Linux."),
            "pt-br": ("SciVelyx Graphs — gráficos científicos e análise de dados",
                      "Figuras de publicação, ajuste de curvas, análise de picos, espectroscopia, estatística, matrizes "
                      "e scripts Python, com migração de projetos do Origin, SciDAVis e QtiPlot. Windows, macOS e "
                      "Linux.")}, NAV_GRAPHS),
        ("md/index.html", "md/index.html", "../", "md/", {
            "en": ("SciVelyx MD — molecular dynamics: visualization and analysis",
                   "LAMMPS, GROMACS, NAMD, AMBER and HOOMD-blue trajectories and DFT structures: 3D view, OVITO-style "
                   "modifier pipeline, materials and biomolecule analyses, ReaxFF, and every result as editable "
                   "SciVelyx Graphs sheets and graphs."),
            "pt-br": ("SciVelyx MD — dinâmica molecular: visualização e análise",
                      "Trajetórias do LAMMPS, GROMACS, NAMD, AMBER e HOOMD-blue e estruturas de DFT: vista 3D, "
                      "pipeline de modificadores como no OVITO, análises de materiais e de biomoléculas, ReaxFF, e "
                      "cada resultado como planilhas e gráficos editáveis do SciVelyx Graphs.")}, NAV_MD),
        ("dft/index.html", "dft/index.html", "../", "dft/", {
            "en": ("SciVelyx DFT — inputs and outputs of DFT codes",
                   "Read and write the inputs and outputs of SIESTA, Quantum ESPRESSO, VASP, CASTEP, FHI-aims, CP2K "
                   "and ABACUS: an input editor with live validation, structures, convergence, bands, DOS, charge "
                   "densities, phonons and transport, with every result as editable SciVelyx Graphs sheets and "
                   "graphs."),
            "pt-br": ("SciVelyx DFT — entradas e saídas de códigos DFT",
                      "Leia e escreva as entradas e saídas do SIESTA, Quantum ESPRESSO, VASP, CASTEP, FHI-aims, CP2K "
                      "e ABACUS: editor de entradas com validação ao vivo, estruturas, convergência, bandas, DOS, "
                      "densidades de carga, fônons e transporte, com cada resultado como planilhas e gráficos "
                      "editáveis do SciVelyx Graphs.")}, NAV_DFT),
        ("math/index.html", "math/index.html", "../", "math/", {
            "en": ("SciVelyx Math — symbolic and numerical mathematics in notebooks",
                   "Algebra, calculus, equations, linear algebra, special functions, transforms and graphics in "
                   "notebooks, with Mathematica, Octave and Scilab function names, block diagrams and every plot as "
                   "an editable SciVelyx Graphs project."),
            "pt-br": ("SciVelyx Math — matemática simbólica e numérica em cadernos",
                      "Álgebra, cálculo, equações, álgebra linear, funções especiais, transformadas e gráficos em "
                      "cadernos, com os nomes de funções do Mathematica, Octave e Scilab, diagramas de blocos e cada "
                      "gráfico como um projeto editável do SciVelyx Graphs.")}, NAV_MATH),
        ("notebook/index.html", "notebook/index.html", "../", "notebook/", {
            "en": ("SciVelyx Notebook — research with your own sources, with a local AI",
                   "Add papers, documents, data, audio and video to a notebook, ask Mio and get answers that cite "
                   "the passage, make summaries, study guides and audio overviews, all on your computer."),
            "pt-br": ("SciVelyx Notebook — pesquisa com as suas próprias fontes, com IA local",
                      "Adicione artigos, documentos, dados, áudio e vídeo a um caderno, pergunte à Mio e receba "
                      "respostas que citam a passagem, gere resumos, guias de estudo e resumos em áudio, tudo no seu "
                      "computador.")}, NAV_NOTEBOOK),
        ("guides/index.html", "guides/index.html", "../", "guides/", {
            "en": ("Guides — user manuals of the SciVelyx Suite (PDF and web)",
                   "The user manuals of SciVelyx Graphs, MD, DFT, Math and Notebook, in PDF and on the web, in "
                   "English and Portuguese, and the video tutorials."),
            "pt-br": ("Guias — manuais do usuário da SciVelyx Suite (PDF e web)",
                      "Os manuais do usuário do SciVelyx Graphs, MD, DFT, Math e Notebook, em PDF e na web, em inglês "
                      "e português, e os vídeos tutoriais.")}, NAV_GUIDES),
        ("404.html", "404.html", "{{ABS}}", "404.html", {
            "en": ("Page not found — SciVelyx Suite", "This page does not exist.")}, NAV_SUITE),
    ]
    for src, dst, rel, url, texts, nav in specs:
        for lang, (title, desc) in texts.items():
            LANG = lang
            L = LANGS[lang]
            path = SITE / src if lang == "en" else SITE / lang / src
            if not check(path.exists(), f"{lang}: page {src} exists"):
                path = SITE / src
            text = path.read_text(encoding="utf-8")
            if "{{GUIDE_CARDS}}" in text:
                text = text.replace("{{GUIDE_CARDS}}", guide_cards(lang))
            r, aroot = rel, rel + ("../" if lang != "en" else "")
            links = nav[lang]
            if dst == "404.html":                   # served from any depth: absolute paths under the base
                r = aroot = f"{BASE}/"
                links = [(label, r + href) for label, href in links]
            app = src.split("/")[0] if src.split("/")[0] in APPS else "graphs"
            pages[L["prefix"] + dst] = fill(text, common_values(r, url, title, desc, nav_links(links), lang, aroot,
                                                                app))
    for lang in LANGS:
        LANG = lang
        for app in MANUAL_APPS:
            items = guides(lang, app)
            for k, g in enumerate(items):
                dst, text = render_guide(g, items, k, lang, app)
                pages[dst] = text
    LANG = "en"
    for dst, text in pages.items():
        (OUT / dst).parent.mkdir(parents=True, exist_ok=True)
        (OUT / dst).write_text(text, encoding="utf-8")
    (OUT / ".nojekyll").write_text("")
    # read by Help → Search for updates in each application (a static file: nothing is sent by the program)
    apps = CONFIG["apps"]
    (OUT / "version.json").write_text(json.dumps(
        {name: {"version": a["version"], "download": a["release_url"], "notes": a.get("releases_url", "")}
         for name, a in apps.items() if "release_url" in a}, indent=1) + "\n", encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}sitemap.xml\n")
    urls = [SITE_URL + d.removesuffix("index.html") for d in pages if d != "404.html"]
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{html.escape(u)}</loc></url>\n" for u in urls) + "</urlset>\n")
    print(f"Built {len(pages)} pages into {OUT.relative_to(ROOT)}/ for {SITE_URL}")
    validate({k: v for k, v in pages.items() if k != "404.html"})
    skipped = confidentiality(pages)
    if failures:
        print(f"\n{len(failures)} check(s) failed")
        return 1
    print("\nall checks passed" + (f" (skipped: {skipped})" if skipped else ""))
    return 0


def serve() -> None:
    import functools
    import http.server
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(OUT))
    print("Serving _site/ on http://localhost:8000/ (Ctrl+C stops)")
    http.server.ThreadingHTTPServer(("", 8000), handler).serve_forever()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--serve", action="store_true")
    args = ap.parse_args()
    code = build()
    if args.serve and code == 0:
        serve()
    sys.exit(code)
