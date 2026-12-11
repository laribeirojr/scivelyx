#!/usr/bin/env python3
"""Bring the user guides of SciVelyx DFT and SciVelyx Math from their source repositories into the website.

    python import_guides.py SITE_REPO DFT_REPO MATH_REPO

- screenshots of the real program (docs/screenshots/*.png) → site/assets/<app>/*.webp (at most 1600 px wide);
- docs/guide/content/{<app>,pt-br/<app>}/*.md → content/{<app>,pt-br/<app>}/*.md, with:
  the website's own Installation and Questions pages, the screenshots at the end of the sections they illustrate,
  development notes left out (version numbers in parentheses, clone instructions, repository paths),
  and SciVelyx DFT's long Analyses page split in four pages.
The repositories' guides stay the source of Mio's index; the website keeps these copies.
"""
import re
import sys
from pathlib import Path

from PIL import Image

SITE_REPO, DFT, MATH = (Path(a) for a in sys.argv[1:4])
REPO = {"dft": DFT, "math": MATH}

# ------------------------------------------------------------------------------------------------ screenshots
SHOTS = {
    "dft": ["v0.10.0_phonons_nacl_dispersion_dos", "v0.4.0_vasp_md", "v0.4.0_pw_vc_relax", "v0.3.0_pw_input_form",
            "v0.3.0_problems", "v0.19.2_siesta_task_wizard", "v0.5.0_kpath_dialog", "v0.20.0_opengl_view",
            "v0.5.0_siesta_bands", "v0.6.0_siesta_fe_pdos", "v0.6.0_vasp_fat_bands", "v0.7.0_grid_siesta_drho",
            "v0.9.0_build_slab_adsorbate", "v0.19.3_siesta_scf_diagnosis", "v0.19.2_siesta_convergence",
            "v0.19.4_vaspkit_dialog", "v0.20.1_fourier_map_rutile", "v0.21.0_pyprocar_parametric_bands",
            "v0.22.4_qatk_tetra_dos", "v0.14.0_runs_live_pwx_relax", "v0.14.0_submit_dialog_slurm",
            "v0.15.0_python_dock_example_bands_dos", "v0.19.1_mio_input_proposal", "v0.19.1_mio_convergence",
            "v0.11.0_fermi_surface_al", "v0.12.0_tbtrans_chain", "v0.6.0_lobster_cohp"],
    "math": ["v0.4.0_math_equations", "v0.2.0_math_notebook", "v0.2.0_math_graph", "v0.2.0_math_error_interrupt",
             "v0.3.0_math_algebra_calculus", "v0.3.0_math_octave_scilab", "v0.4.0_math_heat_equation",
             "v0.5.0_math_linear_algebra", "v0.6.0_math_special_functions", "v0.8.0_math_numerics_control",
             "v0.10.0_math_physics_transforms", "v0.9.0_math_interop_mathematica", "v0.9.0_math_interop_programs",
             "v0.9.0_math_interop_nb", "v0.7.0_math_graphics_mathematica", "v0.7.0_math_graphics_octave",
             "v0.13.0_math_xcos_editor", "v0.13.0_math_xcos_notebook", "v0.13.0_math_xcos_simulation",
             "v0.11.0_math_console", "v0.12.0_math_performance_codegen", "v0.15.0_math_mio_cell",
             "v0.15.0_math_mio_errors"],
}


def short(name: str) -> str:
    """v0.4.0_vasp_md → vasp-md (the file name on the website)."""
    return re.sub(r"^v[\d.]+_(math_)?", "", name).replace("_", "-")


def convert():
    for app, names in SHOTS.items():
        out = SITE_REPO / "site" / "assets" / app
        out.mkdir(parents=True, exist_ok=True)
        for n in names:
            im = Image.open(REPO[app] / "docs" / "screenshots" / f"{n}.png").convert("RGB")
            if im.width > 1600:
                im = im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS)
            im.save(out / f"{short(n)}.webp", quality=82, method=6)


# ------------------------------------------------------------------------- figures: (page, section, shot, en, pt)
# section = index of the "## " heading the figure closes (0 = first); -1 = before the first heading
FIG = {
    "dft": [
        ("index", 1, "v0.4.0_vasp_md",
         "A VASP molecular-dynamics run: every step in a table, energies, temperature and SCF convergence as graphs, "
         "the cell in the Structure dock.",
         "Uma dinâmica molecular do VASP: cada passo em uma tabela, energias, temperatura e convergência do SCF em "
         "gráficos, a célula no painel Structure."),
        ("inputs", 0, "v0.19.2_siesta_task_wizard",
         "The task wizard of a new SIESTA input: task, k-point mesh, cut-off, basis, spin, relaxation and molecular "
         "dynamics.",
         "O assistente de tarefas de um input novo do SIESTA: tarefa, malha de pontos k, corte, base, spin, relaxação "
         "e dinâmica molecular."),
        ("inputs", 1, "v0.3.0_problems",
         "A pw.x input with its problems underlined as you type and listed in the Problems tab.",
         "Um input do pw.x com os problemas sublinhados enquanto você digita e listados na aba Problems."),
        ("inputs", 2, "v0.3.0_pw_input_form",
         "The form beside the text of a pw.x input: both edit the same file.",
         "O formulário ao lado do texto de um input do pw.x: os dois editam o mesmo arquivo."),
        ("inputs", 4, "v0.5.0_kpath_dialog",
         "The band path in the Brillouin zone of an fcc cell, with the special points and the K_POINTS card it "
         "writes.",
         "O caminho de bandas na zona de Brillouin de uma célula fcc, com os pontos especiais e o cartão K_POINTS "
         "que ele escreve."),
        ("inputs", 5, "v0.20.0_opengl_view",
         "The interactive OpenGL view of a structure beside its atom table.",
         "A vista OpenGL interativa de uma estrutura ao lado da tabela de átomos."),
        ("inputs", 6, "v0.19.2_siesta_convergence",
         "A k-point convergence study of SIESTA: energy, forces and pressure of each run and the converged mesh.",
         "Um estudo de convergência em pontos k do SIESTA: energia, forças e pressão de cada rodada e a malha "
         "convergida."),
        ("analyses", 0, "v0.4.0_pw_vc_relax",
         "A pw.x variable-cell relaxation: energy, forces, pressure and volume of every ionic step.",
         "Uma relaxação com célula variável do pw.x: energia, forças, pressão e volume de cada passo iônico."),
        ("analyses", 1, "v0.5.0_siesta_bands",
         "The band structure of a SIESTA run with the gap and the band edges in the summary.",
         "A estrutura de bandas de uma rodada do SIESTA com o gap e as bordas de banda no resumo."),
        ("analyses", 2, "v0.6.0_siesta_fe_pdos",
         "The spin-polarised projected density of states of bcc iron from SIESTA.",
         "A densidade de estados projetada com spin do ferro bcc, do SIESTA."),
        ("analyses", 3, "v0.7.0_grid_siesta_drho",
         "A SIESTA density difference as an isosurface on the structure and as a contour map on a plane.",
         "Uma diferença de densidade do SIESTA como isossuperfície sobre a estrutura e como mapa de contorno em um "
         "plano."),
        ("siesta", -1, "v0.19.3_siesta_scf_diagnosis",
         "The diagnosis of a SIESTA SCF that did not converge, with the changes it proposes.",
         "O diagnóstico de um SCF do SIESTA que não convergiu, com as mudanças que ele propõe."),
        ("vaspkit", -1, "v0.19.4_vaspkit_dialog",
         "A VASPKIT task and its answers: the files go next to the input.",
         "Uma tarefa do VASPKIT e as respostas dela: os arquivos vão para a pasta do input."),
        ("structure-tools", 0, "v0.20.1_fourier_map_rutile",
         "A Fourier map of rutile: the structure, the isosurface and a lattice-plane section.",
         "Um mapa de Fourier do rutilo: a estrutura, a isossuperfície e um corte por um plano da rede."),
        ("structure-tools", 1, "v0.9.0_build_slab_adsorbate",
         "A slab with an adsorbate built in the structure editor, with its atom table.",
         "Uma placa com um adsorbato montada no editor de estruturas, com a tabela de átomos."),
        ("more-analyses", 0, "v0.21.0_pyprocar_parametric_bands",
         "PyProcar-style parametric bands, coloured by the weight of the projections.",
         "Bandas paramétricas no estilo do PyProcar, coloridas pelo peso das projeções."),
        ("more-analyses", 4, "v0.22.4_qatk_tetra_dos",
         "A density of states by the tetrahedron method, with the integrated number of states.",
         "Uma densidade de estados pelo método do tetraedro, com o número de estados integrado."),
        ("runs", 0, "v0.14.0_runs_live_pwx_relax",
         "A pw.x relaxation running from the window: its progress in the Runs dock, energy and forces as it goes.",
         "Uma relaxação do pw.x rodando a partir da janela: o progresso no painel Runs, energia e forças ao longo do "
         "cálculo."),
        ("runs", 1, "v0.14.0_submit_dialog_slurm",
         "Submitting to a Slurm queue through ssh: the settings and the batch script that will be sent.",
         "Envio para uma fila Slurm por ssh: as opções e o script de lote que será enviado."),
        ("scripts", 0, "v0.15.0_python_dock_example_bands_dos",
         "The Python dock: an example script reads bands and DOS and sends them to SciVelyx Graphs.",
         "O painel Python: um script de exemplo lê bandas e DOS e os envia ao SciVelyx Graphs."),
        ("mio", 0, "v0.19.1_mio_convergence",
         "Mio answers whether a SIESTA relaxation converged, from the program's own reader.",
         "A Mio responde se uma relaxação do SIESTA convergiu, a partir do leitor do próprio programa."),
        ("mio", 1, "v0.19.1_mio_input_proposal",
         "An input proposed by Mio, checked by the program and written only after the yes.",
         "Um input proposto pela Mio, conferido pelo programa e escrito só depois do sim."),
    ],
    "math": [
        ("index", 2, "v0.2.0_math_notebook",
         "The notebook: code cells with typeset results and text cells.",
         "O caderno: células de código com resultados tipografados e células de texto."),
        ("notebook", 0, "v0.2.0_math_error_interrupt",
         "An error marked on its line and an interrupted cell; the kernel keeps its variables.",
         "Um erro marcado na sua linha e uma célula interrompida; o kernel guarda as variáveis."),
        ("notebook", 2, "v0.2.0_math_graph",
         "A graph in the notebook, with the button that sends it to SciVelyx Graphs.",
         "Um gráfico no caderno, com o botão que o envia ao SciVelyx Graphs."),
        ("mathematics", 0, "v0.3.0_math_algebra_calculus",
         "Algebra and calculus with SymPy and with Mathematica's names.",
         "Álgebra e cálculo com o SymPy e com os nomes do Mathematica."),
        ("mathematics", 1, "v0.4.0_math_heat_equation",
         "The heat equation solved by the method of lines and drawn at four times.",
         "A equação do calor resolvida pelo método das linhas e desenhada em quatro instantes."),
        ("mathematics", 2, "v0.5.0_math_linear_algebra",
         "Exact linear algebra: eigensystems, characteristic polynomials, matrix exponentials and null spaces.",
         "Álgebra linear exata: autossistemas, polinômios característicos, exponenciais de matrizes e núcleos."),
        ("mathematics", 3, "v0.6.0_math_special_functions",
         "Special functions at any precision and Bessel functions drawn.",
         "Funções especiais em qualquer precisão e funções de Bessel desenhadas."),
        ("mathematics", 4, "v0.8.0_math_numerics_control",
         "A linear system and its Bode diagram with Scilab's control functions.",
         "Um sistema linear e o seu diagrama de Bode com as funções de controle do Scilab."),
        ("mathematics", 5, "v0.10.0_math_physics_transforms",
         "Integral transforms and a Fourier series in Mathematica's conventions.",
         "Transformadas integrais e uma série de Fourier nas convenções do Mathematica."),
        ("functions", 0, "v0.9.0_math_interop_mathematica",
         "Cells written in Mathematica's syntax.",
         "Células escritas na sintaxe do Mathematica."),
        ("functions", 1, "v0.9.0_math_interop_programs",
         "Cells run by your own Octave and Scilab, with the variables going in and coming back.",
         "Células rodadas pelo seu Octave e pelo seu Scilab, com as variáveis indo e voltando."),
        ("graphics", 1, "v0.7.0_math_graphics_mathematica",
         "Mathematica's Plot with its legend, drawn in the notebook.",
         "O Plot do Mathematica com a legenda, desenhado no caderno."),
        ("graphics", 2, "v0.7.0_math_graphics_octave",
         "Octave's figures: subplots with a line, bars, a surface and a contour map.",
         "Figuras do Octave: subplots com uma linha, barras, uma superfície e um mapa de contorno."),
        ("files", 0, "v0.9.0_math_interop_nb",
         "A Mathematica notebook opened as a notebook, its typeset input read as text.",
         "Um caderno do Mathematica aberto como caderno, com a entrada tipografada lida como texto."),
        ("xcos", 0, "v0.13.0_math_xcos_notebook",
         "A block diagram built in a cell and simulated; the scope's signals are drawn below it.",
         "Um diagrama de blocos montado em uma célula e simulado; os sinais do osciloscópio aparecem abaixo."),
        ("xcos", 1, "v0.13.0_math_xcos_editor",
         "The diagram editor with the palettes on the left.",
         "O editor de diagramas com as paletas à esquerda."),
        ("scripts", 0, "v0.11.0_math_console",
         "The console and the script editor under the notebook, on the notebook's kernel.",
         "O console e o editor de scripts abaixo do caderno, no kernel do caderno."),
        ("scripts", 4, "v0.12.0_math_performance_codegen",
         "C and Fortran generated from formulas, compiled with your own compiler.",
         "C e Fortran gerados a partir de fórmulas, compilados com o seu próprio compilador."),
        ("mio", 0, "v0.15.0_math_mio_cell",
         "Mio turns a computation in words into a cell, checked by a second route.",
         "A Mio transforma uma conta em palavras em uma célula, conferida por um segundo caminho."),
        ("mio", 1, "v0.15.0_math_mio_errors",
         "Mio explains the errors of the notebook's cells.",
         "A Mio explica os erros das células do caderno."),
    ],
}

# ------------------------------------------------------------------------------------ text changes per page
INSTALL_LINK = {
    "dft": {"en": "## Installing\n\nSee [Installation]({{ROOT}}dft/docs/install/): the installers carry Python and every "
                  "library, the DFT codes are installed by you, and Run ▸ Programs of the codes finds them.\n",
            "pt-br": "## Instalação\n\nVeja [Instalação]({{ROOT}}dft/docs/install/): os instaladores trazem o Python e "
                     "todas as bibliotecas, os códigos de DFT são instalados por você, e Run ▸ Programs of the codes "
                     "os encontra.\n"},
}
MATH_START = {
    "en": ("Install it in a clone with `pip install -e \".[gui]\"` and open a notebook with `scivelyx-math gui` (or\n"
           "`scivelyx-math gui notes.svmath`).",
           "Install it as described in [Installation]({{ROOT}}math/docs/install/) and open SciVelyx Math from the menu\n"
           "of your system, or with `scivelyx-math gui` (or `scivelyx-math gui notes.svmath`)."),
    "pt-br": ("Instale num clone com `pip install -e \".[gui]\"` e abra um caderno com `scivelyx-math gui` (ou\n"
              "`scivelyx-math gui notas.svmath`).",
              "Instale como descrito em [Instalação]({{ROOT}}math/docs/install/) e abra o SciVelyx Math pelo menu do\n"
              "seu sistema, ou com `scivelyx-math gui` (ou `scivelyx-math gui notas.svmath`)."),
}
MATH_COVERAGE = {
    "en": ("## Coverage", "## Which functions are there",
           "The program carries the list of every function of the three programs: whether it is in SciVelyx Math, "
           "how complete it is and how it was checked; a function left out says why (audio, images, the programs' "
           "own environment …). Ask Mio \"does Octave's ode45 exist?\" or \"is scilab.ui_observer there?\": she reads "
           "that list.\n"),
    "pt-br": ("## Cobertura", "## Quais funções existem",
              "O programa traz a lista de todas as funções dos três programas: se está no SciVelyx Math, quão completa "
              "é e como foi conferida; uma função que ficou de fora diz por quê (áudio, imagens, o ambiente dos "
              "próprios programas …). Pergunte à Mio \"o Octave tem ode45?\" ou \"scilab.ui_observer existe?\": ela "
              "lê essa lista.\n"),
}

# SciVelyx DFT's analyses page → four pages (indices of its "## " sections, in the order they are kept)
SPLIT = {
    "analyses": {"keep": [0, 1, 2, 3, 4]},
    "siesta": {"from": [5], "en": "SIESTA analyses", "pt-br": "Análises do SIESTA",
               "lead": {"en": "SciVelyx DFT carries the analyses of SIESTA's Util programs and its own diagnoses of "
                              "SIESTA runs.",
                        "pt-br": "O SciVelyx DFT traz as análises dos programas da pasta Util do SIESTA e os seus "
                                 "próprios diagnósticos de rodadas do SIESTA."}},
    "vaspkit": {"from": [6], "en": "VASPKIT tasks", "pt-br": "Tarefas do VASPKIT",
                "lead": {"en": "VASPKIT's pre- and post-processing tasks for VASP, by their numbers.",
                         "pt-br": "As tarefas de pré- e pós-processamento do VASPKIT para o VASP, pelos seus "
                                  "números."}},
    "structure-tools": {"from": [7, 8, 10, 13], "en": "Structure and model tools",
                        "pt-br": "Ferramentas de estrutura e de modelos",
                        "lead": {"en": "Crystallographic and modelling tools in the tradition of VESTA, p4vasp, BURAI "
                                       "and GDIS.",
                                 "pt-br": "Ferramentas cristalográficas e de modelagem na tradição do VESTA, do "
                                          "p4vasp, do BURAI e do GDIS."}},
    "more-analyses": {"from": [9, 11, 12, 14, 15, 16, 17], "en": "More analyses", "pt-br": "Mais análises",
                      "lead": {"en": "PyProcar's plots, the AiiDAlab app's plugins, Materials Studio's and "
                                     "QuantumATK's analyses, and the post-processing programs of Quantum ESPRESSO "
                                     "and ABACUS.",
                               "pt-br": "Os gráficos do PyProcar, os plugins do app do AiiDAlab, as análises do "
                                        "Materials Studio e do QuantumATK, e os programas de pós-processamento do "
                                        "Quantum ESPRESSO e do ABACUS."}},
}


def sections(text: str):
    """head (title and lead) and the list of '## ' sections, each with its heading line."""
    parts = re.split(r"(?m)^(?=## )", text)
    return parts[0], parts[1:]


def clean(text: str) -> str:
    text = re.sub(r" ?\((?:since |desde |from |a partir da )?\d+\.\d+\.\d+\)", "", text)     # (0.22.0)
    text = re.sub(r" ?\(\d+\.\d+\.\d+(?:, [^)]*)?\)", "", text)
    return text


def figure(app, shot, caption):
    return f"\n![{caption}]({{{{AROOT}}}}assets/{app}/{short(shot)}.webp)\n"


def add_figures(app, page, lang, text):
    head, secs = sections(text)
    for p, k, shot, en, pt in FIG[app]:
        if p != page:
            continue
        cap = en if lang == "en" else pt
        if k < 0:
            head = head.rstrip("\n") + "\n" + figure(app, shot, cap) + "\n"
        else:
            secs[k] = secs[k].rstrip("\n") + "\n" + figure(app, shot, cap) + "\n"
    return head + "".join(secs)


def import_app(app):
    src = REPO[app] / "docs" / "guide" / "content"
    for lang in ("en", "pt-br"):
        base = src / app if lang == "en" else src / "pt-br" / app
        out = SITE_REPO / "content" / (app if lang == "en" else f"pt-br/{app}")
        out.mkdir(parents=True, exist_ok=True)
        pages = {f.stem: f.read_text(encoding="utf-8") for f in base.glob("*.md")}
        if app == "dft":
            head, secs = sections(pages["index"])
            secs[0] = INSTALL_LINK["dft"][lang] + "\n"
            pages["index"] = head + "".join(secs)
            head, secs = sections(pages.pop("analyses"))
            for slug, spec in SPLIT.items():
                if slug == "analyses":
                    pages[slug] = head + "".join(secs[i] for i in spec["keep"])
                else:
                    body = [secs[i] for i in spec["from"]]
                    if len(body) == 1:                       # one section: the page title is its heading
                        body = [body[0].split("\n", 1)[1].lstrip("\n")]
                    pages[slug] = f"# {spec[lang]}\n\n{spec['lead'][lang]}\n\n" + "".join(body)
        else:
            old, new = MATH_START[lang]
            assert old in pages["index"], (lang, "start")
            pages["index"] = pages["index"].replace(old, new)
            h_old, h_new, body = MATH_COVERAGE[lang]
            t = pages["functions"]
            i = t.index(h_old)
            pages["functions"] = t[:i] + h_new + "\n\n" + body
        for slug, text in pages.items():
            text = add_figures(app, slug, lang, clean(text))
            (out / f"{slug}.md").write_text(text.rstrip("\n") + "\n", encoding="utf-8")
        print(app, lang, sorted(pages))


convert()
import_app("dft")
import_app("math")
