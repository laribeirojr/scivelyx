#!/usr/bin/env python3
"""Pages of SciVelyx DFT and SciVelyx Math in the model of site/md/index.html (English and Portuguese).

    python make_app_pages2.py SITE_REPO

Uses the screenshots in site/assets/<app>/ (written by import_guides.py) with their true sizes.
"""
import html
import json
import sys
from pathlib import Path

from PIL import Image

SITE = Path(sys.argv[1]) / "site"


def size(app, name):
    with Image.open(SITE / "assets" / app / f"{name}.webp") as im:
        return im.size


def shot(app, name, caption, alt, gallery, short_cap, lang, lazy=True, frame=True, cls=""):
    w, h = size(app, name)
    zoom = "Click to enlarge" if lang == "en" else "Clique para ampliar"
    src = f"{{{{AROOT}}}}assets/{app}/{name}.webp"
    load = 'loading="lazy" decoding="async"' if lazy else 'fetchpriority="high" decoding="async"'
    a = (f'<a class="shot{cls}" href="{src}" data-full="{src}"\n'
         f'                   data-caption="{html.escape(caption)}" data-gallery="{gallery}">\n'
         f'                  <img src="{src}" width="{w}" height="{h}" {load}\n'
         f'                       alt="{html.escape(alt)}" />\n'
         f'                </a>')
    if frame:
        a = f'<div class="shot-frame">\n                {a}\n              </div>'
    return (f'<figure>\n              {a}\n              <figcaption>{short_cap} '
            f'<span class="zoom-hint">{zoom}</span></figcaption>\n            </figure>')


def feature_split(sid, eyebrow, title, lead, items, link, fig, reverse=False):
    lis = "\n".join(f"                <li><strong>{h}</strong> {t}</li>" for h, t in items)
    link_html = f'\n              <p><a class="text-link" href="{link[1]}">{link[0]}</a></p>' if link else ""
    return f'''      <section id="{sid}" class="section" aria-labelledby="{sid}-title">
        <div class="container">
          <div class="feature-split{' reverse' if reverse else ''}">
            <div class="feature-copy">
              <p class="eyebrow">{eyebrow}</p>
              <h2 id="{sid}-title">{title}</h2>
              <p class="lead">
                {lead}
              </p>
              <ul class="feature-list">
{lis}
              </ul>{link_html}
            </div>
            {fig}
          </div>
        </div>
      </section>
'''


def dark_section(sid, eyebrow, title, lead, items, link, app, name, caption, alt, short_cap, lang):
    lis = "\n".join(f"                <li><strong>{h}</strong> {t}</li>" for h, t in items)
    w, h = size(app, name)
    zoom = "Click to enlarge" if lang == "en" else "Clique para ampliar"
    src = f"{{{{AROOT}}}}assets/{app}/{name}.webp"
    return f'''      <section id="{sid}" class="section panel-dark ai-section" aria-labelledby="{sid}-title">
        <div class="container">
          <div class="ai-grid landscape">
            <div>
              <p class="eyebrow">{eyebrow}</p>
              <h2 id="{sid}-title">{title}</h2>
              <p class="lead">
                {lead}
              </p>
              <ul class="feature-list">
{lis}
              </ul>
              <div class="actions">
                <a class="btn btn-primary" href="{link[1]}">{link[0]}</a>
              </div>
            </div>
            <figure class="ai-palette">
              <a class="shot" href="{src}" data-full="{src}"
                 data-caption="{html.escape(caption)}" data-gallery="{sid}">
                <img src="{src}" width="{w}" height="{h}" loading="lazy" decoding="async"
                     alt="{html.escape(alt)}" />
              </a>
              <figcaption>{short_cap} <span class="zoom-hint">{zoom}</span></figcaption>
            </figure>
          </div>
        </div>
      </section>
'''


def cards_section(sid, eyebrow, title, lead, cards, figs):
    cs = "\n".join(f'''            <div class="mini-card">
              <span class="num">{i:02d}</span>
              <h3>{t}</h3>
              <p>{p}</p>
            </div>''' for i, (t, p) in enumerate(cards, 1))
    pair = ""
    if figs:
        pair = '\n          <div class="gallery-pair" style="margin-top: 30px">\n            ' + \
               "\n            ".join(figs) + "\n          </div>"
    return f'''      <section id="{sid}" class="section" aria-labelledby="{sid}-title">
        <div class="container">
          <div class="section-head">
            <p class="eyebrow">{eyebrow}</p>
            <h2 id="{sid}-title">{title}</h2>
            <p class="lead">
              {lead}
            </p>
          </div>
          <div class="mini-grid">
{cs}
          </div>{pair}
        </div>
      </section>
'''


def download_section(app, name, key, lang, extra_notes, files):
    if lang == "en":
        head = (f"Download SciVelyx {name}.",
                f"Version {{{{{key}_VERSION}}}} is finished; its installers for Windows, macOS and Linux are being "
                f"prepared and will be published here. During the testing phase they will be open to invited "
                f"testers.")
        plat = [("Windows", "Installer without administrator rights, or a portable zip. Windows 10 and 11, 64-bit."),
                ("macOS", "Disk image: drag the app to Applications. macOS 11 or later."),
                ("Linux", "One AppImage that runs on most distributions, or a plain folder. x86_64.")]
        btn = "Installers next"
        notes = [("Not code-signed yet.", "Windows SmartScreen may warn once (More info → Run anyway); on macOS, "
                  "Control-click the app → Open the first time. <a href=\"docs/install/\">Installation guide</a>."),
                 ("Checksums.", "Every release publishes <code>SHA256SUMS.txt</code>."),
                 ("Command line included.", f"Every package also contains <code>scivelyx-{app}</code>.")]
    else:
        head = (f"Baixe o SciVelyx {name}.",
                f"A versão {{{{{key}_VERSION}}}} está concluída; os instaladores para Windows, macOS e Linux estão em "
                f"preparação e serão publicados aqui. Durante a fase de testes, ficarão abertos aos testadores "
                f"convidados.")
        plat = [("Windows", "Instalador sem direitos de administrador, ou um zip portátil. Windows 10 e 11, 64 bits."),
                ("macOS", "Imagem de disco: arraste o app para Aplicativos. macOS 11 ou mais novo."),
                ("Linux", "Um AppImage que roda na maioria das distribuições, ou uma pasta simples. x86_64.")]
        btn = "Instaladores em breve"
        notes = [("Ainda sem assinatura de código.", "O Windows SmartScreen pode avisar uma vez (Mais informações → "
                  "Executar assim mesmo); no macOS, Control-clique no app → Abrir na primeira vez. "
                  "<a href=\"docs/install/\">Guia de instalação</a>."),
                 ("Somas de verificação.", "Cada versão publica <code>SHA256SUMS.txt</code>."),
                 ("Linha de comando incluída.", f"Cada pacote também traz <code>scivelyx-{app}</code>.")]
    cards = []
    for (pname, ptext), fl in zip(plat, files):
        items = "\n".join(f"                <li>{f'<code>' + f + '</code>' if f.startswith('…') else f}</li>" for f in fl)
        cards.append(f'''            <article class="platform-card">
              <h3>{pname}</h3>
              <p>{ptext}</p>
              <p><span class="status live">{btn}</span></p>
              <ul class="artifact-list">
{items}
              </ul>
            </article>''')
    ns = "\n".join(f"            <li><strong>{h}</strong> {t}</li>" for h, t in notes + extra_notes)
    eyebrow = "Download" if lang == "en" else "Baixar"
    return f'''      <section id="download" class="section panel-dark download-section" aria-labelledby="download-title">
        <div class="container">
          <div class="section-head">
            <p class="eyebrow">{eyebrow}</p>
            <h2 id="download-title">{head[0]}</h2>
            <p class="lead">
              {head[1]}
            </p>
          </div>
          <div class="download-grid three">
{chr(10).join(cards)}
          </div>
          <ul class="download-notes">
{ns}
          </ul>
        </div>
      </section>
'''


def faq_section(lang, items, app):
    eyebrow = "FAQ" if lang == "en" else "Perguntas"
    title = "Questions, answered plainly." if lang == "en" else "Perguntas, respondidas sem rodeios."
    more = ('More in the <a href="docs/faq/">questions of the manual</a>.' if lang == "en" else
            'Mais nas <a href="docs/faq/">perguntas do manual</a>.')
    ds = "\n".join(f'''            <details>
              <summary>{q}</summary>
              <p>{a}</p>
            </details>''' for q, a in items)
    return f'''      <section id="faq" class="section" aria-labelledby="faq-title">
        <div class="container faq-grid">
          <div class="section-head">
            <p class="eyebrow">{eyebrow}</p>
            <h2 id="faq-title">{title}</h2>
            <p class="lead">{more}</p>
          </div>
          <div class="faq">
{ds}
          </div>
        </div>
      </section>
'''


def page(app, lang, C):
    name, key = C["name"], C["key"]
    c = C[lang]
    import re
    plain = lambda s: re.sub(r"<[^>]+>", "", s)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "SoftwareApplication", "@id": f"{{{{SITE_URL}}}}{app}/#app", "name": f"SciVelyx {name}",
         "applicationCategory": "ScientificApplication", "operatingSystem": "Windows 10, Windows 11, macOS 11+, Linux",
         "description": c["ld"], "softwareVersion": f"{{{{{key}_VERSION}}}}", "url": f"{{{{SITE_URL}}}}{app}/",
         "screenshot": f"{{{{SITE_URL}}}}assets/{app}/{C['hero'][0]}.webp", "featureList": c["features"]},
        {"@type": "FAQPage", "@id": f"{{{{SITE_URL}}}}{app}/#faq", "mainEntity": [
            {"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}}
            for q, a in c["faq"]]}]}
    ldtxt = json.dumps(ld, ensure_ascii=False, indent=2).replace("\n", "\n      ")
    hw, hh = size(app, C["hero"][0])
    hsrc = f"{{{{AROOT}}}}assets/{app}/{C['hero'][0]}.webp"
    zoom = "Click the image to enlarge" if lang == "en" else "Clique na imagem para ampliar"
    chips = "\n".join(f'              <span class="chip"><strong>{n}</strong> {t}</span>' for n, t in c["chips"])
    platforms = "Windows, macOS &amp; Linux" if lang == "en" else "Windows, macOS e Linux"
    fine = ("Testing phase next: the installers are being prepared. No account, no telemetry." if lang == "en" else
            "Fase de testes a seguir: os instaladores estão em preparação. Sem conta, sem telemetria.")
    btns = (("See the download", "User manual", "Manual (PDF)") if lang == "en" else
            ("Ver o download", "Manual do usuário", "Manual (PDF)"))
    body = "".join(C["sections"](lang))
    final = c["final"]
    return f'''<!doctype html>
<html lang="{{{{HTML_LANG}}}}">
  <head>
{{{{> head}}}}
    <script type="application/ld+json">
      {ldtxt}
    </script>
  </head>

  <body>
{{{{> header}}}}

    <main id="main">
      <section class="hero" aria-labelledby="hero-title">
        <div class="container hero-grid">
          <div class="hero-copy">
            <p class="eyebrow">SciVelyx {name} · v{{{{{key}_VERSION}}}} · {platforms}</p>
            <h1 id="hero-title">Science in Motion. <span class="mark">Data in Focus.</span></h1>
            <p class="lead">
              {c["lead"]}
            </p>
            <div class="actions">
              <a class="btn btn-primary" href="docs/">{btns[1]}</a>
              <a class="btn btn-ghost" href="#download">{btns[0]}</a>
              <a class="btn btn-ghost" href="{{{{AROOT}}}}downloads/{{{{MANUAL_PDF}}}}">{btns[2]}</a>
            </div>
            <p class="fineprint">{fine}</p>
            <div class="chips" aria-label="{'At a glance' if lang == 'en' else 'Em resumo'}">
{chips}
            </div>
          </div>
          <div class="hero-visual">
            <a class="shot hero-shot" href="{hsrc}" data-full="{hsrc}"
               data-caption="{html.escape(c['hero_caption'])}"
               data-gallery="hero">
              <img src="{hsrc}" width="{hw}" height="{hh}" fetchpriority="high" decoding="async"
                   alt="{html.escape(c['hero_alt'])}" />
            </a>
            <span class="zoom-hint">{zoom}</span>
          </div>
        </div>
      </section>

{body}{download_section(app, name, key, lang, c["download_notes"], C["files"])}
{faq_section(lang, c["faq"], app)}
      <section class="final-cta" aria-labelledby="final-title">
        <div class="container">
          <p class="eyebrow eyebrow-center">{final[0]}</p>
          <h2 id="final-title">{final[1]}</h2>
          <p>{final[2]}</p>
          <div class="actions actions-center">
            <a class="btn btn-primary" href="docs/">{btns[1]}</a>
            <a class="btn btn-ghost" href="{{{{AROOT}}}}downloads/{{{{MANUAL_PDF}}}}">{btns[2]}</a>
          </div>
        </div>
      </section>
    </main>

{{{{> footer}}}}
  </body>
</html>
'''


# ===================================================================================================== SciVelyx DFT
def dft_sections(lang):
    E = lang == "en"
    A = "dft"
    out = []
    out.append(cards_section(
        "inputs", "Inputs" if E else "Entradas",
        "Write the input with the code's own rules." if E else "Escreva o input com as regras do próprio código.",
        ("Every code has its editor: keywords highlighted, completed and explained, units, live checks that point at "
         "the line, and a form beside the text that edits the same file. Templates per task start a new input." if E else
         "Cada código tem o seu editor: palavras-chave realçadas, completadas e explicadas, unidades, verificações ao "
         "vivo que apontam a linha, e um formulário ao lado do texto que edita o mesmo arquivo. Modelos por tarefa "
         "começam um input novo."),
        [("SIESTA, QE, VASP" if E else "SIESTA, QE, VASP",
          "FDF with its blocks and %include; pw.x namelists and cards with PWgui's form; INCAR, KPOINTS and POSCAR." if E else
          "FDF com os blocos e %include; namelists e cartões do pw.x com o formulário do PWgui; INCAR, KPOINTS e POSCAR."),
         ("CASTEP, FHI-aims, CP2K, ABACUS",
          ".cell and .param; control.in and geometry.in; CP2K's sections checked against its own schema; INPUT, STRU "
          "and KPT." if E else
          ".cell e .param; control.in e geometry.in; as seções do CP2K conferidas com o próprio esquema dele; INPUT, "
          "STRU e KPT."),
         ("Structures and k-paths" if E else "Estruturas e caminhos k",
          "Convert a structure from one code to another, build supercells, slabs and tubes, and pick the band path in "
          "the Brillouin zone." if E else
          "Converta uma estrutura de um código para outro, construa supercélulas, placas e tubos, e escolha o caminho "
          "de bandas na zona de Brillouin.")],
        [shot(A, "pw-input-form", "The form beside the text of a pw.x input: both edit the same file." if E else
              "O formulário ao lado do texto de um input do pw.x: os dois editam o mesmo arquivo.",
              "A Quantum ESPRESSO input with its form and the structure in 3D." if E else
              "Um input do Quantum ESPRESSO com o formulário e a estrutura em 3D.", "inputs",
              "A pw.x input and its form." if E else "Um input do pw.x e o formulário.", lang),
         shot(A, "kpath-dialog", "The band path in the Brillouin zone of an fcc cell, with the K_POINTS card it writes."
              if E else "O caminho de bandas na zona de Brillouin de uma célula fcc, com o cartão K_POINTS que ele escreve.",
              "The Brillouin zone of an fcc lattice with a band path and its special points." if E else
              "A zona de Brillouin de uma rede fcc com um caminho de bandas e os pontos especiais.", "inputs",
              "The band path dialog." if E else "O diálogo do caminho de bandas.", lang)]))
    out.append(dark_section(
        "analyses", "Analyses" if E else "Análises",
        "From the output to the figure of the paper." if E else "Da saída à figura do artigo.",
        ("Outputs are read step by step as the codes write them, and every result has its table and graph: "
         "convergence, bands, densities of states, charges, grids, phonons, transport." if E else
         "As saídas são lidas passo a passo como os códigos as escrevem, e cada resultado tem a sua tabela e o seu "
         "gráfico: convergência, bandas, densidades de estados, cargas, grades, fônons, transporte."),
        [("Every ionic step." if E else "Cada passo iônico.",
          "Energies, forces, stress, positions, eigenvalues, Fermi level, magnetic moments and charges." if E else
          "Energias, forças, tensões, posições, autovalores, nível de Fermi, momentos magnéticos e cargas."),
         ("Electronic structure." if E else "Estrutura eletrônica.",
          "Bands with the gap and band edges, DOS and PDOS, fat bands, COOP/COHP, Fermi surfaces, unfolding." if E else
          "Bandas com o gap e as bordas de banda, DOS e PDOS, fat bands, COOP/COHP, superfícies de Fermi, desdobramento."),
         ("Grids." if E else "Grades.",
          "Charge densities, potentials and other grids as isosurfaces, plane cuts and averages." if E else
          "Densidades de carga, potenciais e outras grades como isossuperfícies, cortes em planos e médias."),
         ("The codes' own tools." if E else "As ferramentas dos próprios códigos.",
          "SIESTA's Util programs, VASPKIT's tasks, Quantum ESPRESSO's and ABACUS's post-processing." if E else
          "Os programas da Util do SIESTA, as tarefas do VASPKIT, o pós-processamento do Quantum ESPRESSO e do ABACUS.")],
        ("Read the guide" if E else "Leia o guia", "docs/analyses/"), A, "phonons-nacl-dispersion-dos",
        "Phonon dispersion and density of states of NaCl, with the structure." if E else
        "Dispersão e densidade de estados de fônons do NaCl, com a estrutura.",
        "Phonon dispersion curves along a high-symmetry path beside the phonon DOS of NaCl." if E else
        "Curvas de dispersão de fônons ao longo de um caminho de alta simetria ao lado da DOS de fônons do NaCl.",
        "Phonons of NaCl." if E else "Fônons do NaCl.", lang))
    out.append(cards_section(
        "results", "Results" if E else "Resultados",
        "Bands, densities and charges, read and drawn." if E else "Bandas, densidades e cargas, lidas e desenhadas.",
        ("Each view is a table you can sort and a graph you can send to SciVelyx Graphs (Ctrl+G) with its data." if E else
         "Cada vista é uma tabela que você pode ordenar e um gráfico que você pode enviar ao SciVelyx Graphs (Ctrl+G) "
         "com os dados."),
        [("Bands and DOS" if E else "Bandas e DOS",
          "Spin-polarised and spin–orbit bands, projections on atoms and orbitals, the DOS beside the bands." if E else
          "Bandas com spin e com spin–órbita, projeções em átomos e orbitais, a DOS ao lado das bandas."),
         ("Densities" if E else "Densidades",
          "Isosurfaces on the structure, contour maps on any lattice plane, planar and macroscopic averages." if E else
          "Isossuperfícies sobre a estrutura, mapas de contorno em qualquer plano da rede, médias planares e "
          "macroscópicas."),
         ("Beyond the ground state" if E else "Além do estado fundamental",
          "Phonons, optics, effective masses, elastic constants, equations of state, NEB paths and transport." if E else
          "Fônons, óptica, massas efetivas, constantes elásticas, equações de estado, caminhos NEB e transporte.")],
        [shot(A, "vasp-fat-bands", "Fat bands from a VASP PROCAR: the weight of a projection as the size of the points."
              if E else "Fat bands de um PROCAR do VASP: o peso de uma projeção como o tamanho dos pontos.",
              "VASP bands drawn with point sizes proportional to an orbital projection." if E else
              "Bandas do VASP com tamanhos de ponto proporcionais a uma projeção orbital.", "results",
              "Fat bands of VASP." if E else "Fat bands do VASP.", lang),
         shot(A, "grid-siesta-drho", "A SIESTA density difference as an isosurface and as a contour map on a plane."
              if E else "Uma diferença de densidade do SIESTA como isossuperfície e como mapa de contorno em um plano.",
              "A charge-density difference drawn as isosurfaces on a molecule and as a contour map." if E else
              "Uma diferença de densidade de carga desenhada como isossuperfícies sobre uma molécula e como mapa de "
              "contorno.", "results", "A density difference." if E else "Uma diferença de densidade.", lang)]))
    out.append(feature_split(
        "runs", "Runs" if E else "Execução",
        "Run here, on a cluster, or over ssh." if E else "Rode aqui, em um cluster ou por ssh.",
        ("Start the input of the current tab with your own installation of the code, follow it while it runs, or "
         "submit it to a queue. The results open when it ends." if E else
         "Inicie o input da aba atual com a sua instalação do código, acompanhe enquanto roda, ou envie para uma "
         "fila. Os resultados abrem quando termina."),
        [("This computer:" if E else "Este computador:",
          "processes and threads, progress in the Runs dock, stop and restart." if E else
          "processos e threads, progresso no painel Runs, parar e continuar."),
         ("Queues:" if E else "Filas:",
          "the batch script for Slurm, PBS or Torque, written and submitted here or through ssh." if E else
          "o script de lote para Slurm, PBS ou Torque, escrito e enviado aqui ou por ssh."),
         ("Series of runs:" if E else "Séries de rodadas:",
          "a local queue, convergence studies and archives of a run with its provenance." if E else
          "uma fila local, estudos de convergência e arquivos de uma rodada com a sua procedência."),
         ("Python:" if E else "Python:",
          "a console and scripts that read files, run codes and send results, in the window or in the terminal." if E else
          "um console e scripts que leem arquivos, rodam códigos e enviam resultados, na janela ou no terminal.")],
        ("Runs, step by step" if E else "Execução, passo a passo", "docs/runs/"),
        shot(A, "runs-live-pwx-relax", "A pw.x relaxation running from the window, with energy and forces as it goes."
             if E else "Uma relaxação do pw.x rodando a partir da janela, com energia e forças ao longo do cálculo.",
             "The Runs dock with a running Quantum ESPRESSO relaxation and its convergence graphs." if E else
             "O painel Runs com uma relaxação do Quantum ESPRESSO em andamento e os gráficos de convergência.",
             "runs", "A run in progress." if E else "Uma rodada em andamento.", lang), reverse=True))
    out.append(feature_split(
        "mio", "Mio, the AI assistant" if E else "Mio, a assistente de IA",
        "Ask in plain words. Nothing is written without your yes." if E else
        "Pergunte com as suas palavras. Nada é escrito sem o seu sim.",
        ("Mio answers questions about your files and prepares inputs, in English, Portuguese or Spanish. Her language "
         "model runs on your computer." if E else
         "A Mio responde perguntas sobre os seus arquivos e prepara inputs, em inglês, português ou espanhol. O modelo "
         "de linguagem dela roda no seu computador."),
        [("About your run:" if E else "Sobre a sua rodada:",
          "<em>did it converge?</em>, <em>what is the gap?</em>, <em>the charges of the last step</em> — answered by "
          "the program's own readers." if E else
          "<em>convergiu?</em>, <em>qual é o gap?</em>, <em>as cargas do último passo</em> — respondido pelos leitores "
          "do próprio programa."),
         ("Inputs from a sentence:" if E else "Inputs a partir de uma frase:",
          "a complete input for any of the seven codes, checked by the program and written only after you say yes." if E else
          "um input completo para qualquer um dos sete códigos, conferido pelo programa e escrito só depois do seu sim."),
         ("Scripts and the manual:" if E else "Scripts e o manual:",
          "tested script recipes, answers that follow this manual." if E else
          "receitas de script testadas, respostas que seguem este manual."),
         ("Connectors and MCP:" if E else "Conectores e MCP:",
          "off until you switch them on, every call confirmed; other assistants use SciVelyx DFT through MCP." if E else
          "desligados até você ligá-los, cada chamada confirmada; outros assistentes usam o SciVelyx DFT por MCP.")],
        ("How Mio works" if E else "Como a Mio funciona", "docs/mio/"),
        shot(A, "mio-input-proposal", "An input proposed by Mio, checked by the program and written only after the yes."
             if E else "Um input proposto pela Mio, conferido pelo programa e escrito só depois do sim.",
             "The Mio panel beside a SIESTA input that she proposed." if E else
             "O painel da Mio ao lado de um input do SIESTA proposto por ela.", "mio",
             "The Mio panel." if E else "O painel da Mio.", lang)))
    out.append(feature_split(
        "graphs", "SciVelyx Graphs", "From the output to the figure." if E else "Da saída à figura.",
        ("Ctrl+G opens any result in SciVelyx Graphs: sheets with names and units, graphs in which every element is "
         "editable, and export at the exact size of the journal. Trajectories go to SciVelyx MD (Ctrl+M)." if E else
         "Ctrl+G abre qualquer resultado no SciVelyx Graphs: planilhas com nomes e unidades, gráficos com todos os "
         "elementos editáveis e exportação no tamanho exato da revista. As trajetórias vão ao SciVelyx MD (Ctrl+M)."),
        [("Editable:" if E else "Editável:",
          "the band structure, the DOS or the convergence of a run become a SciVelyx Graphs project." if E else
          "a estrutura de bandas, a DOS ou a convergência de uma rodada viram um projeto do SciVelyx Graphs."),
         ("Independent:" if E else "Independente:",
          "the applications share the file format, not code; each installs and runs alone." if E else
          "os aplicativos compartilham o formato de arquivo, não código; cada um se instala e roda sozinho.")],
        ("Scripts and the Python dock" if E else "Scripts e o painel Python", "docs/scripts/"),
        shot(A, "python-dock-example-bands-dos", "The Python dock: an example script reads bands and DOS and sends them "
             "to SciVelyx Graphs." if E else "O painel Python: um script de exemplo lê bandas e DOS e os envia ao "
             "SciVelyx Graphs.", "The Python dock under a band structure, with a script and its output." if E else
             "O painel Python abaixo de uma estrutura de bandas, com um script e a saída dele.", "graphs",
             "Bands and DOS by a script." if E else "Bandas e DOS por um script.", lang)))
    return out


DFT = {
    "name": "DFT", "key": "DFT", "hero": ("vasp-md",),
    "sections": dft_sections,
    "files": [["…-windows-x64-setup.exe", "…-windows-x64-portable.zip"],
              ["…-macos-arm64.dmg (Apple silicon)", "…-macos-x86_64.dmg (Intel)"],
              ["…-linux-x86_64.AppImage", "…-linux-x86_64.tar.gz"]],
    "en": {
        "lead": "Write and check the input of SIESTA, Quantum ESPRESSO, VASP, CASTEP, FHI-aims, CP2K or ABACUS, run "
                "it, and read what it computed: convergence, bands, densities of states, charge densities, phonons and "
                "transport. Every result opens in SciVelyx Graphs as an editable sheet and graph.",
        "chips": [("7", "DFT codes"), ("1", "window for inputs and outputs"), ("0", "accounts or telemetry")],
        "hero_caption": "A VASP molecular-dynamics run: every step in a table, energies, temperature and SCF "
                        "convergence as graphs, the cell in the Structure dock.",
        "hero_alt": "SciVelyx DFT window with the steps of a VASP run, its energy and temperature graphs and the "
                    "crystal structure.",
        "ld": "Inputs and outputs of DFT codes: SIESTA, Quantum ESPRESSO, VASP, CASTEP, FHI-aims, CP2K and ABACUS, "
              "with an input editor, runs, convergence, bands, densities of states, charge densities, phonons and "
              "transport, and every result as editable SciVelyx Graphs sheets and graphs.",
        "features": ["Inputs and outputs of SIESTA, Quantum ESPRESSO, VASP, CASTEP, FHI-aims, CP2K and ABACUS",
                     "Input editor with completion, help and live checks; form and text in step",
                     "Structure conversion, supercells, slabs, tubes and band paths",
                     "Convergence, bands, DOS, PDOS, fat bands, COOP/COHP, grids, phonons and transport",
                     "SIESTA's Util programs, VASPKIT's tasks, QE's and ABACUS's post-processing",
                     "Runs on this computer, in Slurm, PBS or Torque queues and over ssh",
                     "Python console, scripts and a command line",
                     "Mio, the AI assistant, with a local language model",
                     "Every result sent to SciVelyx Graphs as editable sheets and graphs"],
        "download_notes": [("The DFT codes are not inside.", "Install them as usual; <em>Run ▸ Programs of the "
                            "codes</em> finds them.")],
        "faq": [("Which codes does SciVelyx DFT support?",
                 "SIESTA, Quantum ESPRESSO (pw.x and its other programs), VASP, CASTEP, FHI-aims, CP2K and ABACUS: "
                 "their inputs, outputs and post-processing files."),
                ("Does it include the DFT codes?",
                 "No. Reading and analysing files needs nothing else; to run a calculation from the window, install "
                 "the code and choose it in <em>Run ▸ Programs of the codes</em>."),
                ("Do I need SciVelyx Graphs?",
                 "No: every result has its table and graph in SciVelyx DFT. Install SciVelyx Graphs to edit the "
                 "graphs for a paper."),
                ("Which language is the interface in?",
                 "English. The user manual and this site are in English and Portuguese.")],
        "final": ("Try it with your own run", "Open your next calculation in SciVelyx DFT.",
                  "DFT inputs, runs and results for Windows, macOS and Linux."),
    },
    "pt-br": {
        "lead": "Escreva e confira o input do SIESTA, Quantum ESPRESSO, VASP, CASTEP, FHI-aims, CP2K ou ABACUS, rode-o "
                "e leia o que ele calculou: convergência, bandas, densidades de estados, densidades de carga, fônons e "
                "transporte. Cada resultado abre no SciVelyx Graphs como planilha e gráfico editáveis.",
        "chips": [("7", "códigos DFT"), ("1", "janela para inputs e outputs"), ("0", "contas ou telemetria")],
        "hero_caption": "Uma dinâmica molecular do VASP: cada passo em uma tabela, energias, temperatura e "
                        "convergência do SCF em gráficos, a célula no painel Structure.",
        "hero_alt": "Janela do SciVelyx DFT com os passos de uma rodada do VASP, os gráficos de energia e "
                    "temperatura e a estrutura cristalina.",
        "ld": "Entradas e saídas de códigos DFT: SIESTA, Quantum ESPRESSO, VASP, CASTEP, FHI-aims, CP2K e ABACUS, "
              "com editor de inputs, execução, convergência, bandas, densidades de estados, densidades de carga, "
              "fônons e transporte, e cada resultado como planilhas e gráficos editáveis do SciVelyx Graphs.",
        "features": ["Inputs e outputs do SIESTA, Quantum ESPRESSO, VASP, CASTEP, FHI-aims, CP2K e ABACUS",
                     "Editor de inputs com completar, ajuda e verificações ao vivo; formulário e texto em sincronia",
                     "Conversão de estruturas, supercélulas, placas, tubos e caminhos de bandas",
                     "Convergência, bandas, DOS, PDOS, fat bands, COOP/COHP, grades, fônons e transporte",
                     "Programas da Util do SIESTA, tarefas do VASPKIT, pós-processamento do QE e do ABACUS",
                     "Execução neste computador, em filas Slurm, PBS ou Torque e por ssh",
                     "Console Python, scripts e linha de comando",
                     "Mio, a assistente de IA, com um modelo de linguagem local",
                     "Cada resultado enviado ao SciVelyx Graphs como planilhas e gráficos editáveis"],
        "download_notes": [("Os códigos de DFT não vêm dentro.", "Instale-os como de costume; <em>Run ▸ Programs of "
                            "the codes</em> os encontra.")],
        "faq": [("Quais códigos o SciVelyx DFT suporta?",
                 "SIESTA, Quantum ESPRESSO (pw.x e os outros programas), VASP, CASTEP, FHI-aims, CP2K e ABACUS: os "
                 "inputs, os outputs e os arquivos de pós-processamento deles."),
                ("Ele inclui os códigos de DFT?",
                 "Não. Ler e analisar arquivos não precisa de mais nada; para rodar um cálculo pela janela, instale o "
                 "código e escolha-o em <em>Run ▸ Programs of the codes</em>."),
                ("Preciso do SciVelyx Graphs?",
                 "Não: cada resultado tem a sua tabela e o seu gráfico no SciVelyx DFT. Instale o SciVelyx Graphs "
                 "para editar os gráficos de um artigo."),
                ("Em que idioma está a interface?",
                 "Inglês. O manual do usuário e este site estão em inglês e em português.")],
        "final": ("Experimente com a sua própria rodada", "Abra o seu próximo cálculo no SciVelyx DFT.",
                  "Inputs, execução e resultados de DFT para Windows, macOS e Linux."),
    },
}


# ==================================================================================================== SciVelyx Math
def math_sections(lang):
    E = lang == "en"
    A = "math"
    out = []
    out.append(feature_split(
        "notebook", "The notebook" if E else "O caderno",
        "Code and text cells, results as formulas." if E else "Células de código e de texto, resultados como fórmulas.",
        ("A notebook mixes Python cells, whose results are drawn as formulas, matrices and graphs, with text cells in "
         "Markdown. The kernel runs in its own process: interrupt a long cell and the variables stay." if E else
         "Um caderno mistura células Python, cujos resultados aparecem como fórmulas, matrizes e gráficos, com células "
         "de texto em Markdown. O kernel roda em um processo próprio: interrompa uma célula longa e as variáveis "
         "ficam."),
        [("Files:" if E else "Arquivos:",
          "<code>.svmath</code>, Jupyter <code>.ipynb</code> both ways, Mathematica <code>.nb</code> notebooks opened, "
          "export to HTML, PDF and LaTeX." if E else
          "<code>.svmath</code>, Jupyter <code>.ipynb</code> nos dois sentidos, cadernos <code>.nb</code> do "
          "Mathematica abertos, exportação para HTML, PDF e LaTeX."),
         ("Errors on their line:" if E else "Erros na sua linha:",
          "a failing cell is marked where it failed." if E else "uma célula que falha é marcada onde falhou."),
         ("Examples:" if E else "Exemplos:",
          "<em>Help ▸ Example notebooks</em>, from first steps to block diagrams." if E else
          "<em>Help ▸ Example notebooks</em>, dos primeiros passos aos diagramas de blocos.")],
        ("The notebook, step by step" if E else "O caderno, passo a passo", "docs/notebook/"),
        shot(A, "notebook", "The notebook: code cells with typeset results and text cells." if E else
             "O caderno: células de código com resultados tipografados e células de texto.",
             "A SciVelyx Math notebook with an integral, a solved equation, a series and a matrix." if E else
             "Um caderno do SciVelyx Math com uma integral, uma equação resolvida, uma série e uma matriz.",
             "notebook", "First steps." if E else "Primeiros passos.", lang)))
    out.append(cards_section(
        "mathematics", "Mathematics" if E else "Matemática",
        "Exact when it can be, numerical when it must." if E else "Exata quando pode, numérica quando precisa.",
        ("SymPy, mpmath, NumPy and SciPy in every cell, and the functions of Mathematica, Octave and Scilab under their "
         "own names — <code>mma.Integrate</code>, <code>octave.ode45</code>, <code>scilab.syslin</code> — with the "
         "conventions of each program." if E else
         "SymPy, mpmath, NumPy e SciPy em cada célula, e as funções do Mathematica, do Octave e do Scilab com os "
         "seus próprios nomes — <code>mma.Integrate</code>, <code>octave.ode45</code>, <code>scilab.syslin</code> — "
         "com as convenções de cada programa."),
        [("Algebra, calculus, equations" if E else "Álgebra, cálculo, equações",
          "Simplification, limits, series, integrals, sums; algebraic, differential, difference and partial "
          "differential equations." if E else
          "Simplificação, limites, séries, integrais, somas; equações algébricas, diferenciais, de diferenças e "
          "parciais."),
         ("Linear algebra and numerics" if E else "Álgebra linear e numérico",
          "Exact and floating-point matrices, factorizations, sparse solvers, statistics, optimisation, signals and "
          "control." if E else
          "Matrizes exatas e em ponto flutuante, fatorações, resolvedores esparsos, estatística, otimização, sinais e "
          "controle."),
         ("Functions and physics" if E else "Funções e física",
          "Special functions at any precision, number theory, integral transforms, vector analysis, units and the "
          "CODATA constants." if E else
          "Funções especiais em qualquer precisão, teoria dos números, transformadas integrais, análise vetorial, "
          "unidades e as constantes CODATA.")],
        [shot(A, "algebra-calculus", "Algebra and calculus with SymPy and with Mathematica's names." if E else
              "Álgebra e cálculo com o SymPy e com os nomes do Mathematica.",
              "Notebook cells with integrals, partial fractions, series and limits." if E else
              "Células de um caderno com integrais, frações parciais, séries e limites.", "math",
              "Algebra and calculus." if E else "Álgebra e cálculo.", lang),
         shot(A, "heat-equation", "The heat equation solved by the method of lines and drawn at four times." if E else
              "A equação do calor resolvida pelo método das linhas e desenhada em quatro instantes.",
              "A notebook with the heat equation and its solution plotted at four times." if E else
              "Um caderno com a equação do calor e a solução desenhada em quatro instantes.", "math",
              "A PDE in time." if E else "Uma EDP no tempo.", lang)]))
    out.append(dark_section(
        "graphics", "Graphics" if E else "Gráficos",
        "Every plot is a SciVelyx Graphs project." if E else "Cada gráfico é um projeto do SciVelyx Graphs.",
        ("Mathematica's plots, Octave's and Scilab's figures with their own properties, Manipulate and Animate. The "
         "button under each graph sends it to SciVelyx Graphs with its data, ready to edit." if E else
         "Os gráficos do Mathematica, as figuras do Octave e do Scilab com as suas próprias propriedades, Manipulate "
         "e Animate. O botão abaixo de cada gráfico o envia ao SciVelyx Graphs com os dados, pronto para editar."),
        [("2D and 3D." if E else "2D e 3D.",
          "Functions, data, contours, streamlines, surfaces, bars and charts." if E else
          "Funções, dados, contornos, linhas de corrente, superfícies, barras e gráficos de setores."),
         ("Three styles." if E else "Três estilos.",
          "<code>mma.Plot</code>, <code>octave.plot</code>, <code>scilab.plot2d</code> behave as in their programs." if E else
          "<code>mma.Plot</code>, <code>octave.plot</code>, <code>scilab.plot2d</code> se comportam como nos seus "
          "programas."),
         ("Gaps where they belong." if E else "Lacunas onde devem estar.",
          "Poles and jumps are not joined by a line." if E else "Polos e saltos não são ligados por uma linha.")],
        ("Read the guide" if E else "Leia o guia", "docs/graphics/"), A, "graphics-octave",
        "Octave's figures: subplots with a line, bars, a surface and a contour map." if E else
        "Figuras do Octave: subplots com uma linha, barras, uma superfície e um mapa de contorno.",
        "Four Octave subplots drawn in the notebook." if E else "Quatro subplots do Octave desenhados no caderno.",
        "Octave's subplots." if E else "Subplots do Octave.", lang))
    out.append(feature_split(
        "programs", "Mathematica, Octave, Scilab" if E else "Mathematica, Octave, Scilab",
        "Bring your code and your files." if E else "Traga o seu código e os seus arquivos.",
        ("Cells can be written in Mathematica's syntax, and your own Octave or Scilab can run <code>.m</code> and "
         "<code>.sce</code> code with the variables going both ways. Their data files are read and written by the "
         "program itself." if E else
         "As células podem ser escritas na sintaxe do Mathematica, e o seu Octave ou o seu Scilab podem rodar código "
         "<code>.m</code> e <code>.sce</code> com as variáveis indo e voltando. Os arquivos de dados deles são lidos "
         "e escritos pelo próprio programa."),
        [("<code>%%mathematica</code>", "cells: patterns, rules, pure functions, associations." if E else
          "células: padrões, regras, funções puras, associações."),
         ("<code>%%octave</code>, <code>%%scilab</code>",
          "cells run by the program you installed; it is never bundled." if E else
          "células rodadas pelo programa que você instalou; ele nunca vem embutido."),
         ("Files:" if E else "Arquivos:",
          "MAT (v4 to v7.3), Octave text and binary, Scilab's .sod, CSV, Excel and Parquet." if E else
          "MAT (v4 a v7.3), texto e binário do Octave, .sod do Scilab, CSV, Excel e Parquet.")],
        ("The functions of the three programs" if E else "As funções dos três programas", "docs/functions/"),
        shot(A, "interop-programs", "Cells run by your own Octave and Scilab, with the variables going in and coming "
             "back." if E else "Células rodadas pelo seu Octave e pelo seu Scilab, com as variáveis indo e voltando.",
             "Notebook cells with %%octave and %%scilab code and their results." if E else
             "Células de um caderno com código %%octave e %%scilab e os resultados.", "programs",
             "Octave and Scilab cells." if E else "Células de Octave e Scilab.", lang), reverse=True))
    out.append(cards_section(
        "xcos", "Block diagrams" if E else "Diagramas de blocos",
        "Xcos diagrams, built and simulated." if E else "Diagramas do Xcos, montados e simulados.",
        ("Build Scilab's block diagrams in a cell or in the diagram editor, simulate them, and read the signals back "
         "as data. Scilab's own diagrams and demonstrations open." if E else
         "Monte os diagramas de blocos do Scilab em uma célula ou no editor de diagramas, simule-os e leia os sinais "
         "de volta como dados. Os diagramas e demonstrações do próprio Scilab abrem."),
        [("Palettes" if E else "Paletas",
          "Sources, sinks, continuous and discrete systems, events, routing, mathematical operations and electrical "
          "circuits." if E else
          "Fontes, saídas, sistemas contínuos e discretos, eventos, roteamento, operações matemáticas e circuitos "
          "elétricos."),
         ("Files" if E else "Arquivos",
          "<code>.zcos</code> and <code>.xcos</code> read and written; Scilab opens what SciVelyx Math writes." if E else
          "<code>.zcos</code> e <code>.xcos</code> lidos e escritos; o Scilab abre o que o SciVelyx Math escreve."),
         ("Analysis" if E else "Análise",
          "Linear models of a diagram and equilibrium points, as Scilab's lincos and steadycos." if E else
          "Modelos lineares de um diagrama e pontos de equilíbrio, como o lincos e o steadycos do Scilab.")],
        [shot(A, "xcos-editor", "The diagram editor with the palettes on the left." if E else
              "O editor de diagramas com as paletas à esquerda.",
              "A block diagram with a sine generator, an integrator, a clock and a scope." if E else
              "Um diagrama de blocos com um gerador de seno, um integrador, um relógio e um osciloscópio.", "xcos",
              "The diagram editor." if E else "O editor de diagramas.", lang),
         shot(A, "xcos-simulation", "The scope of a simulated diagram, with its two inputs." if E else
              "O osciloscópio de um diagrama simulado, com as suas duas entradas.",
              "Two signals drawn by a scope block after a simulation." if E else
              "Dois sinais desenhados por um bloco de osciloscópio depois de uma simulação.", "xcos",
              "A simulation." if E else "Uma simulação.", lang)]))
    out.append(feature_split(
        "mio", "Mio, the AI assistant" if E else "Mio, a assistente de IA",
        "Say the computation. Check the cell. Then add it." if E else "Diga a conta. Confira a célula. Depois acrescente.",
        ("In SciVelyx Math Mio's action is a cell. Her language model runs on your computer." if E else
         "No SciVelyx Math a ação da Mio é uma célula. O modelo de linguagem dela roda no seu computador."),
        [("A computation in words:" if E else "Uma conta em palavras:",
          "<em>integrate x^2 sin(x) from 0 to pi</em> becomes the cell you would write." if E else
          "<em>integre x^2 sin(x) de 0 a pi</em> vira a célula que você escreveria."),
         ("Checked twice:" if E else "Conferida duas vezes:",
          "computed in Mio's own kernel and verified by a second route before you see it." if E else
          "calculada no kernel próprio da Mio e verificada por um segundo caminho antes de você vê-la."),
         ("Your yes first:" if E else "Primeiro o seu sim:",
          "the cell is added to the notebook only when you accept it." if E else
          "a célula só entra no caderno quando você a aceita."),
         ("Errors explained:" if E else "Erros explicados:",
          "the failing cells of the notebook, and what each program's function does." if E else
          "as células que falharam no caderno, e o que faz cada função dos programas.")],
        ("How Mio works" if E else "Como a Mio funciona", "docs/mio/"),
        shot(A, "mio-cell", "Mio turns a computation in words into a cell, checked by a second route." if E else
             "A Mio transforma uma conta em palavras em uma célula, conferida por um segundo caminho.",
             "The Mio panel beside a notebook, with a proposed cell." if E else
             "O painel da Mio ao lado de um caderno, com uma célula proposta.", "mio",
             "The Mio panel." if E else "O painel da Mio.", lang)))
    out.append(feature_split(
        "scripts", "Scripts" if E else "Scripts",
        "Console, scripts and batch runs." if E else "Console, scripts e execuções em lote.",
        ("A console and a script editor run on the notebook's kernel; the same notebooks run without a window, with "
         "parameters, many at once." if E else
         "Um console e um editor de scripts rodam no kernel do caderno; os mesmos cadernos rodam sem janela, com "
         "parâmetros, vários de uma vez."),
        [("Command line:" if E else "Linha de comando:",
          "<code>scivelyx-math eval</code>, <code>run</code>, <code>batch</code>, <code>convert</code>." if E else
          "<code>scivelyx-math eval</code>, <code>run</code>, <code>batch</code>, <code>convert</code>."),
         ("Speed:" if E else "Velocidade:",
          "optional SymEngine and FLINT engines, certified digits, C and Fortran generated from formulas and compiled "
          "with your own compiler." if E else
          "motores opcionais SymEngine e FLINT, dígitos certificados, C e Fortran gerados a partir de fórmulas e "
          "compilados com o seu próprio compilador.")],
        ("Console, scripts and batch runs" if E else "Console, scripts e lotes", "docs/scripts/"),
        shot(A, "console", "The console and the script editor under the notebook, on the notebook's kernel." if E else
             "O console e o editor de scripts abaixo do caderno, no kernel do caderno.",
             "A notebook with the console and script editor docked below it." if E else
             "Um caderno com o console e o editor de scripts embaixo.", "scripts",
             "The console." if E else "O console.", lang), reverse=True))
    return out


MATH = {
    "name": "Math", "key": "MATH", "hero": ("equations",),
    "sections": math_sections,
    "files": [["Windows installer and portable zip"], ["Apple silicon and Intel disk images"],
              ["AppImage and tar.gz"]],
    "en": {
        "lead": "Symbolic and numerical mathematics in notebooks: algebra, calculus, equations, linear algebra, "
                "special functions, transforms and graphics, in Python and with the function names of Mathematica, "
                "Octave and Scilab. Every graph opens in SciVelyx Graphs as an editable project.",
        "chips": [("3", "programs' functions by name"), ("1", "notebook for text, code and graphs"),
                  ("0", "accounts or telemetry")],
        "hero_caption": "Differential equations in a notebook: an exact solution, and a damped pendulum solved "
                        "numerically and drawn.",
        "hero_alt": "SciVelyx Math notebook with an ODE solved exactly and the angle and angular velocity of a damped "
                    "pendulum plotted.",
        "ld": "Symbolic and numerical mathematics in notebooks: algebra, calculus, equations, linear algebra, special "
              "functions, transforms and graphics, with Mathematica, Octave and Scilab function names, Xcos block "
              "diagrams and every graph as an editable SciVelyx Graphs project.",
        "features": ["Notebook with code and text cells; results typeset as formulas, matrices and cases",
                     "Python with SymPy, mpmath, NumPy and SciPy",
                     "Mathematica's, Octave's and Scilab's functions under their own names",
                     "Mathematica syntax in cells; Mathematica .nb notebooks opened; Jupyter .ipynb both ways",
                     "Octave and Scilab code run by the programs you installed",
                     "Equations, ODE and PDE, linear algebra, special functions, transforms, units",
                     "Plots and animations sent to SciVelyx Graphs as editable projects",
                     "Xcos block diagrams built, simulated, read and written",
                     "Console, scripts, notebooks with parameters and batch runs; C and Fortran code generation",
                     "Mio, the AI assistant, with a local language model"],
        "download_notes": [("Octave and Scilab are not inside.", "Install them yourself if you want "
                            "<code>%%octave</code> and <code>%%scilab</code> cells.")],
        "faq": [("Do I need Mathematica, Octave or Scilab?",
                 "No. SciVelyx Math computes by itself; Octave and Scilab are used only for <code>%%octave</code> and "
                 "<code>%%scilab</code> cells, if you have them."),
                ("Does it run the Wolfram Language?",
                 "Not all of it. Mathematica's functions are there under their names, and cells can be written in "
                 "Mathematica's syntax, read by the program's own parser."),
                ("Can I open my Jupyter notebooks?",
                 "Yes, in both directions; notebooks also export to HTML, PDF and LaTeX."),
                ("Which language is the interface in?",
                 "English. The user manual and this site are in English and Portuguese.")],
        "final": ("Try it with your own derivation", "Open your next calculation in SciVelyx Math.",
                  "Symbolic and numerical mathematics for Windows, macOS and Linux."),
    },
    "pt-br": {
        "lead": "Matemática simbólica e numérica em cadernos: álgebra, cálculo, equações, álgebra linear, funções "
                "especiais, transformadas e gráficos, em Python e com os nomes de função do Mathematica, do Octave e "
                "do Scilab. Cada gráfico abre no SciVelyx Graphs como um projeto editável.",
        "chips": [("3", "programas com as funções pelo nome"), ("1", "caderno para texto, código e gráficos"),
                  ("0", "contas ou telemetria")],
        "hero_caption": "Equações diferenciais em um caderno: uma solução exata, e um pêndulo amortecido resolvido "
                        "numericamente e desenhado.",
        "hero_alt": "Caderno do SciVelyx Math com uma EDO resolvida exatamente e o ângulo e a velocidade angular de um "
                    "pêndulo amortecido desenhados.",
        "ld": "Matemática simbólica e numérica em cadernos: álgebra, cálculo, equações, álgebra linear, funções "
              "especiais, transformadas e gráficos, com os nomes de função do Mathematica, do Octave e do Scilab, "
              "diagramas de blocos do Xcos e cada gráfico como um projeto editável do SciVelyx Graphs.",
        "features": ["Caderno com células de código e de texto; resultados tipografados como fórmulas, matrizes e casos",
                     "Python com SymPy, mpmath, NumPy e SciPy",
                     "Funções do Mathematica, do Octave e do Scilab com os seus próprios nomes",
                     "Sintaxe do Mathematica nas células; cadernos .nb do Mathematica abertos; Jupyter .ipynb nos dois "
                     "sentidos",
                     "Código do Octave e do Scilab rodado pelos programas que você instalou",
                     "Equações, EDO e EDP, álgebra linear, funções especiais, transformadas, unidades",
                     "Gráficos e animações enviados ao SciVelyx Graphs como projetos editáveis",
                     "Diagramas de blocos do Xcos montados, simulados, lidos e escritos",
                     "Console, scripts, cadernos com parâmetros e execuções em lote; geração de código C e Fortran",
                     "Mio, a assistente de IA, com um modelo de linguagem local"],
        "download_notes": [("O Octave e o Scilab não vêm dentro.", "Instale-os você mesmo se quiser células "
                            "<code>%%octave</code> e <code>%%scilab</code>.")],
        "faq": [("Preciso do Mathematica, do Octave ou do Scilab?",
                 "Não. O SciVelyx Math calcula sozinho; o Octave e o Scilab só são usados nas células "
                 "<code>%%octave</code> e <code>%%scilab</code>, se você os tiver."),
                ("Ele roda a linguagem Wolfram?",
                 "Não toda. As funções do Mathematica estão lá com os seus nomes, e as células podem ser escritas na "
                 "sintaxe do Mathematica, lida pelo analisador do próprio programa."),
                ("Posso abrir meus cadernos Jupyter?",
                 "Sim, nos dois sentidos; os cadernos também são exportados para HTML, PDF e LaTeX."),
                ("Em que idioma está a interface?",
                 "Inglês. O manual do usuário e este site estão em inglês e em português.")],
        "final": ("Experimente com a sua própria dedução", "Abra a sua próxima conta no SciVelyx Math.",
                  "Matemática simbólica e numérica para Windows, macOS e Linux."),
    },
}

for app, C in (("dft", DFT), ("math", MATH)):
    for lang in ("en", "pt-br"):
        out = SITE / ("" if lang == "en" else "pt-br") / app / "index.html"
        out.write_text(page(app, lang, C), encoding="utf-8")
        print("wrote", out)


# ================================================================================================ SciVelyx Notebook
# No screenshots yet: the program's source is only in Drive (the page gets its pictures and manual with them).
sys.path.insert(0, str(Path(__file__).parent))
import importlib.util
_spec = importlib.util.spec_from_file_location("old", Path(__file__).parent / "notebook_text.py")
NB_OLD = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(NB_OLD)


def nb_sections(lang):
    E = lang == "en"
    c = NB_OLD.APPS["notebook"][lang]
    eyebrow, h2, lead = c["cards_head"]
    cards = [(t, f"<strong>{sub}.</strong> {body}") for t, sub, body in c["cards"]]
    out = [cards_section("features", eyebrow, h2, lead, cards, [])]
    lis = "\n".join(f"            <li><strong>{h}</strong> {t}</li>" for h, t in c["mio_items"])
    out.append(f'''      <section id="mio" class="section panel-dark ai-section" aria-labelledby="mio-title">
        <div class="container">
          <div class="section-head">
            <p class="eyebrow">{"Mio, the AI assistant" if E else "Mio, a assistente de IA"}</p>
            <h2 id="mio-title">{c["mio_title"]}</h2>
            <p class="lead">
              {c["mio_lead"]}
            </p>
          </div>
          <ul class="feature-list">
{lis}
          </ul>
        </div>
      </section>
''')
    out.append(f'''      <section id="suite" class="section" aria-labelledby="suite-title">
        <div class="container">
          <div class="section-head">
            <p class="eyebrow">SciVelyx Suite</p>
            <h2 id="suite-title">{c["suite_title"]}</h2>
            <p class="lead">
              {c["suite_p"]}
            </p>
          </div>
          <div class="actions">
            <a class="btn btn-primary" href="{{{{ROOT}}}}graphs/">SciVelyx Graphs</a>
            <a class="btn btn-ghost" href="{{{{ROOT}}}}math/">SciVelyx Math</a>
          </div>
        </div>
      </section>
''')
    return out


def nb_page(lang):
    E = lang == "en"
    c = NB_OLD.APPS["notebook"][lang]
    C = {"name": "Notebook", "key": "NOTEBOOK", "sections": nb_sections,
         "files": [["…-windows-x64-setup.exe", "…-windows-x64-portable.zip"],
                   ["…-macos-arm64.dmg (Apple silicon)", "…-macos-x86_64.dmg (Intel)"],
                   ["…-linux-x86_64.AppImage", "…-linux-x86_64.tar.gz"]]}
    C[lang] = {"lead": c["lead"], "chips": c["chips"], "ld": c["ld_desc"], "features": c["features"],
               "download_notes": [("Models are not inside." if E else "Os modelos não vêm dentro.",
                                   "The language, speech and voice models are downloaded once, from the program." if E
                                   else "Os modelos de linguagem, de fala e de voz são baixados uma vez, pelo programa.")],
               "faq": c["faq"],
               "final": (("Try it with your own sources", "Open your next project in SciVelyx Notebook.",
                          "Research with your own sources for Windows, macOS and Linux.") if E else
                         ("Experimente com as suas próprias fontes", "Abra o seu próximo projeto no SciVelyx Notebook.",
                          "Pesquisa com as suas próprias fontes para Windows, macOS e Linux."))}
    html_ = page("notebook", lang, {**C, "hero": ("",)}) if False else None
    return C


def nb_render(lang):
    E = lang == "en"
    C = nb_page(lang)
    c = C[lang]
    body = "".join(nb_sections(lang))
    card_txt = (f"Version {{{{NOTEBOOK_VERSION}}}} is finished. Installers for Windows, macOS and Linux are next; "
                f"pictures of the program and the user manual come with them." if E else
                f"A versão {{{{NOTEBOOK_VERSION}}}} está concluída. Os instaladores para Windows, macOS e Linux vêm a "
                f"seguir; as imagens do programa e o manual do usuário chegam junto com eles.")
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "SoftwareApplication", "@id": "{{SITE_URL}}notebook/#app", "name": "SciVelyx Notebook",
         "applicationCategory": "ScientificApplication", "operatingSystem": "Windows 10, Windows 11, macOS 11+, Linux",
         "description": c["ld"], "softwareVersion": "{{NOTEBOOK_VERSION}}", "url": "{{SITE_URL}}notebook/",
         "featureList": c["features"]}]}
    ldtxt = json.dumps(ld, ensure_ascii=False, indent=2).replace("\n", "\n      ")
    chips = "\n".join(f'              <span class="chip"><strong>{n}</strong> {t}</span>' for n, t in c["chips"])
    return f'''<!doctype html>
<html lang="{{{{HTML_LANG}}}}">
  <head>
{{{{> head}}}}
    <script type="application/ld+json">
      {ldtxt}
    </script>
  </head>

  <body>
{{{{> header}}}}

    <main id="main">
      <section class="hero" aria-labelledby="hero-title">
        <div class="container hero-grid">
          <div class="hero-copy">
            <p class="eyebrow">SciVelyx Notebook · v{{{{NOTEBOOK_VERSION}}}} · {"Windows, macOS &amp; Linux" if E else "Windows, macOS e Linux"}</p>
            <h1 id="hero-title">Science in Motion. <span class="mark">Data in Focus.</span></h1>
            <p class="lead">
              {c["lead"]}
            </p>
            <div class="actions">
              <a class="btn btn-primary" href="#features">{"What it does" if E else "O que faz"}</a>
              <a class="btn btn-ghost" href="#download">{"See the download" if E else "Ver o download"}</a>
            </div>
            <div class="chips" aria-label="{'At a glance' if E else 'Em resumo'}">
{chips}
            </div>
          </div>
          <div class="hero-visual">
            <article class="app-card featured">
              <span class="status live">{"Installers next" if E else "Instaladores em breve"} · v{{{{NOTEBOOK_VERSION}}}}</span>
              <h3>SciVelyx Notebook</h3>
              <p>{card_txt}</p>
            </article>
          </div>
        </div>
      </section>

{body}{download_section("notebook", "Notebook", "NOTEBOOK", lang, c["download_notes"], C["files"]).replace('<a href="docs/install/">Installation guide</a>.', '').replace('<a href="docs/install/">Guia de instalação</a>.', '')}
{faq_section(lang, c["faq"], "notebook").replace(' <p class="lead">More in the <a href="docs/faq/">questions of the manual</a>.</p>', '').replace('<p class="lead">More in the <a href="docs/faq/">questions of the manual</a>.</p>', '').replace('<p class="lead">Mais nas <a href="docs/faq/">perguntas do manual</a>.</p>', '')}
    </main>

{{{{> footer}}}}
  </body>
</html>
'''


for lang in ("en", "pt-br"):
    out = SITE / ("" if lang == "en" else "pt-br") / "notebook" / "index.html"
    out.write_text(nb_render(lang), encoding="utf-8")
    print("wrote", out)
