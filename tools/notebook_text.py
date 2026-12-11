APPS = {}

# ---------------------------------------------------------------------------------------------------------------- DFT
APPS["dft"] = {
    "name": "DFT",
    "key": "DFT",
    "en": {
        "h1": "From the input to the band structure, <span class=\"mark\">in one window.</span>",
        "lead": "Write and check the input of your DFT code, read what it computed, and follow the calculation to "
                "the figure: convergence, bands, densities of states, charge densities, phonons and transport. "
                "Every result opens in SciVelyx Graphs as an editable sheet and graph.",
        "chips": [("7", "DFT codes"), ("1", "window for input and output"), ("0", "accounts or telemetry")],
        "ld_desc": "Input and output of DFT codes: SIESTA, Quantum ESPRESSO, VASP, CASTEP, FHI-aims, CP2K and "
                   "ABACUS, with an input editor, structure view, convergence, bands, densities of states, charge "
                   "densities, phonons and transport, and every result as editable SciVelyx Graphs sheets and graphs.",
        "features": [
            "SIESTA, Quantum ESPRESSO, VASP, CASTEP, FHI-aims, CP2K and ABACUS inputs and outputs",
            "Input editor with highlighting, completion, units, help and live validation; form and text kept in step",
            "Templates per task and per code",
            "Energies, forces and stress of every ionic step, with convergence graphs",
            "Band structures along k-paths, DOS, projected DOS, COOP/COHP and fat bands",
            "Charge densities, potentials and other grids as cuts and isosurfaces",
            "Supercells, surfaces and defects",
            "Phonons, optical response and transport (TranSIESTA and TBtrans)",
            "Run the codes locally, on a cluster (SLURM, PBS, Torque) or over ssh",
            "Python console and scripts; every result sent to SciVelyx Graphs as editable sheets and graphs",
        ],
        "cards_head": ("What it does", "Both sides of the calculation.",
                       "The input you are about to run and the output you got back, in the same program and with "
                       "the same checks."),
        "cards": [
            ("Inputs", "An editor for each code",
             "FDF, pw.x namelists, INCAR, KPOINTS, POSCAR, CASTEP's .cell and .param, FHI-aims' control.in and "
             "geometry.in, CP2K and ABACUS inputs. Keywords are completed, explained and checked while you type; a "
             "form beside the text edits the same file."),
            ("Outputs", "Every step, read",
             "Energies, forces, stress, positions, eigenvalues, Fermi levels, magnetic moments and charges of every "
             "ionic step, with tables and graphs. Outputs are read as the codes write them, and the tests compare "
             "them with the codes' own files."),
            ("Electrons", "Bands, DOS and charge",
             "Band structures along high-symmetry paths, DOS and projected DOS, bond analyses, fat bands, and "
             "charge densities and potentials drawn as cuts and isosurfaces."),
            ("Structures", "Build and convert",
             "Move structures between the codes, build supercells, surfaces and defects, and look at them in 3D. "
             "Trajectories go to SciVelyx MD as files."),
            ("Beyond the ground state", "Phonons, response, transport",
             "Phonon dispersions and densities, optical response, effective masses, Fermi surfaces, and "
             "transport with TranSIESTA and TBtrans."),
            ("Running", "Where the codes run",
             "Start a calculation on your computer, submit it to SLURM, PBS or Torque, or run it over ssh, and read "
             "the results when it ends. The codes themselves are installed by you."),
        ],
        "mio_title": "Describe the calculation. Check it. Then write the input.",
        "mio_lead": "Mio, the AI assistant of the suite, runs a language model on your computer. In SciVelyx DFT she "
                    "answers questions about your files and proposes inputs.",
        "mio_items": [
            ("About your files:", "the energy of the last step, whether a run converged, the gap, the charges — "
                                  "answered by the program's own readers."),
            ("An input from a sentence:", "a complete input for any of the seven codes, made with the program's "
                                          "templates and checked by its checker. It is written only after you say yes, "
                                          "next to the structure and never over a file."),
            ("Scripts and the manual:", "tested script recipes, answers that follow the user guide."),
            ("Connectors and MCP:", "switched off until you turn them on, with every call recorded; other "
                                    "assistants can use SciVelyx DFT through MCP."),
        ],
        "suite_title": "Part of one suite.",
        "suite_p": "Results go to SciVelyx Graphs as editable sheets and graphs. Structures and trajectories go to "
                   "SciVelyx MD as files. The applications share the format, not code, so each one installs and "
                   "runs on its own.",
        "faq": [
            ("Which codes does SciVelyx DFT support?",
             "SIESTA, Quantum ESPRESSO, VASP, CASTEP, FHI-aims, CP2K and ABACUS."),
            ("Do I need the codes installed?",
             "To read and edit files, no. To run a calculation from the window, yes: SciVelyx DFT starts the "
             "programs you have installed, and does not include them."),
            ("Does it work with my VASP, CASTEP or FHI-aims files?",
             "Yes. The readers are checked against the files the codes themselves write, including real runs."),
        ],
    },
    "pt-br": {
        "h1": "Da entrada à estrutura de bandas, <span class=\"mark\">em uma só janela.</span>",
        "lead": "Escreva e confira a entrada do seu código DFT, leia o que ele calculou e acompanhe o cálculo até a "
                "figura: convergência, bandas, densidades de estados, densidades de carga, fônons e transporte. "
                "Cada resultado abre no SciVelyx Graphs como planilha e gráfico editáveis.",
        "chips": [("7", "códigos DFT"), ("1", "janela para entrada e saída"), ("0", "contas ou telemetria")],
        "ld_desc": "Entrada e saída de códigos DFT: SIESTA, Quantum ESPRESSO, VASP, CASTEP, FHI-aims, CP2K e ABACUS, "
                   "com editor de entradas, vista da estrutura, convergência, bandas, densidades de estados, "
                   "densidades de carga, fônons e transporte, e cada resultado como planilhas e gráficos editáveis "
                   "do SciVelyx Graphs.",
        "features": [
            "Entradas e saídas do SIESTA, Quantum ESPRESSO, VASP, CASTEP, FHI-aims, CP2K e ABACUS",
            "Editor de entradas com realce, completar, unidades, ajuda e validação ao vivo; formulário e texto "
            "sempre em sincronia",
            "Modelos por tarefa e por código",
            "Energias, forças e tensões de cada passo iônico, com gráficos de convergência",
            "Estruturas de bandas ao longo de caminhos k, DOS, DOS projetada, COOP/COHP e fat bands",
            "Densidades de carga, potenciais e outras grades como cortes e isossuperfícies",
            "Supercélulas, superfícies e defeitos",
            "Fônons, resposta óptica e transporte (TranSIESTA e TBtrans)",
            "Execução dos códigos no seu computador, em cluster (SLURM, PBS, Torque) ou por ssh",
            "Console Python e scripts; cada resultado enviado ao SciVelyx Graphs como planilhas e gráficos editáveis",
        ],
        "cards_head": ("O que faz", "Os dois lados do cálculo.",
                       "A entrada que você vai rodar e a saída que voltou, no mesmo programa e com as mesmas "
                       "verificações."),
        "cards": [
            ("Entradas", "Um editor para cada código",
             "FDF, namelists do pw.x, INCAR, KPOINTS, POSCAR, .cell e .param do CASTEP, control.in e geometry.in do "
             "FHI-aims, entradas do CP2K e do ABACUS. As palavras-chave são completadas, explicadas e conferidas "
             "enquanto você digita; um formulário ao lado do texto edita o mesmo arquivo."),
            ("Saídas", "Cada passo, lido",
             "Energias, forças, tensões, posições, autovalores, níveis de Fermi, momentos magnéticos e cargas de cada "
             "passo iônico, com tabelas e gráficos. As saídas são lidas como os códigos as escrevem, e os testes as "
             "comparam com os arquivos dos próprios códigos."),
            ("Elétrons", "Bandas, DOS e carga",
             "Estruturas de bandas ao longo de caminhos de alta simetria, DOS e DOS projetada, análises de ligação, "
             "fat bands, e densidades de carga e potenciais desenhados como cortes e isossuperfícies."),
            ("Estruturas", "Construir e converter",
             "Leve estruturas de um código para outro, construa supercélulas, superfícies e defeitos e veja tudo em "
             "3D. As trajetórias vão ao SciVelyx MD como arquivos."),
            ("Além do estado fundamental", "Fônons, resposta, transporte",
             "Dispersões e densidades de fônons, resposta óptica, massas efetivas, superfícies de Fermi e transporte "
             "com TranSIESTA e TBtrans."),
            ("Execução", "Onde os códigos rodam",
             "Inicie um cálculo no seu computador, envie-o ao SLURM, PBS ou Torque, ou rode por ssh, e leia os "
             "resultados quando terminar. Os códigos em si são instalados por você."),
        ],
        "mio_title": "Descreva o cálculo. Confira. Depois escreva a entrada.",
        "mio_lead": "A Mio, a assistente de IA da suíte, roda um modelo de linguagem no seu computador. No SciVelyx "
                    "DFT ela responde perguntas sobre os seus arquivos e propõe entradas.",
        "mio_items": [
            ("Sobre os seus arquivos:", "a energia do último passo, se uma rodada convergiu, o gap, as cargas — "
                                        "respondido pelos próprios leitores do programa."),
            ("Uma entrada a partir de uma frase:", "uma entrada completa para qualquer um dos sete códigos, feita com "
                                                   "os modelos do programa e conferida pelo verificador dele. Só é "
                                                   "escrita depois do seu sim, ao lado da estrutura e nunca sobre um "
                                                   "arquivo."),
            ("Scripts e o manual:", "receitas de script testadas, respostas que seguem o guia do usuário."),
            ("Conectores e MCP:", "desligados até você ligá-los, com cada chamada registrada; outros assistentes "
                                  "podem usar o SciVelyx DFT por MCP."),
        ],
        "suite_title": "Parte de uma só suíte.",
        "suite_p": "Os resultados vão ao SciVelyx Graphs como planilhas e gráficos editáveis. Estruturas e "
                   "trajetórias vão ao SciVelyx MD como arquivos. Os aplicativos compartilham o formato, não código; "
                   "cada um se instala e roda sozinho.",
        "faq": [
            ("Quais códigos o SciVelyx DFT suporta?",
             "SIESTA, Quantum ESPRESSO, VASP, CASTEP, FHI-aims, CP2K e ABACUS."),
            ("Preciso ter os códigos instalados?",
             "Para ler e editar arquivos, não. Para rodar um cálculo pela janela, sim: o SciVelyx DFT inicia os "
             "programas que você instalou e não os inclui."),
            ("Funciona com os meus arquivos do VASP, CASTEP ou FHI-aims?",
             "Sim. Os leitores são conferidos com os arquivos que os próprios códigos escrevem, inclusive de "
             "rodadas reais."),
        ],
    },
}

# --------------------------------------------------------------------------------------------------------------- Math
APPS["math"] = {
    "name": "Math",
    "key": "MATH",
    "en": {
        "h1": "Symbolic and numerical mathematics, <span class=\"mark\">typeset in a notebook.</span>",
        "lead": "Algebra, calculus, equations, linear algebra, special functions, transforms and graphics, written "
                "in Python and answered as formulas. Use the function names you know from Mathematica, Octave and "
                "Scilab, and send any plot to SciVelyx Graphs as an editable project.",
        "chips": [("3", "function libraries by name"), ("1", "notebook for text, code and plots"),
                  ("0", "accounts or telemetry")],
        "ld_desc": "Symbolic and numerical mathematics in notebooks: algebra, calculus, equations, linear algebra, "
                   "special functions, transforms and graphics, with Mathematica, Octave and Scilab function names, "
                   "Xcos block diagrams and every plot as an editable SciVelyx Graphs project.",
        "features": [
            "Notebook with code and text cells; results drawn as formulas, matrices and cases",
            "Python with SymPy, mpmath, NumPy and SciPy",
            "Mathematica's, Octave's and Scilab's functions under their own names",
            "Mathematica syntax in %%mathematica cells; Mathematica .nb notebooks open as notebooks",
            "Octave and Scilab .m and .sce files run by the Octave or Scilab you installed",
            "Equations and ODE/PDE solving, linear algebra, special functions, number theory, transforms",
            "Plots and animations that go to SciVelyx Graphs as editable projects",
            "Xcos-style block diagrams, built in code or in an editor, and simulated",
            "Units and the CODATA 2022 constants",
            "Optional fast engines (SymEngine, FLINT) and C and Fortran code generation with your own compilers",
            "Console, scripts, notebooks with parameters and batch runs; Jupyter .ipynb both ways",
        ],
        "cards_head": ("What it does", "A notebook for the mathematics of a paper.",
                       "Write the derivation, check it numerically and draw the figure without leaving the page."),
        "cards": [
            ("Algebra and calculus", "Exact and in any precision",
             "Simplify, expand, factor, differentiate, integrate, take limits and series. Results come back as "
             "typeset formulas, and numbers can be asked for at any precision."),
            ("Equations", "Algebraic, ODE, PDE",
             "Solve and reduce equations and systems, differential, difference and partial differential equations, "
             "eigenproblems and Green's functions, with the numerical solvers of Octave and Scilab beside them."),
            ("Linear algebra", "Dense and sparse",
             "Eigensystems, factorizations, matrix functions and exponentials, sparse matrices and iterative "
             "solvers, with the conventions (signs, orderings) of the programs whose names you use."),
            ("Functions and transforms", "Special, integral, summation",
             "Special functions, number theory, polynomials, combinatorics, Laplace, Fourier, Z and Hankel "
             "transforms, generating functions, vector analysis and wavelets."),
            ("Graphics", "Every plot is a project",
             "2D and 3D plots, contours, streamlines, charts, and Manipulate and Animate. Send any figure to "
             "SciVelyx Graphs with its data, ready to edit and export."),
            ("Control and simulation", "Xcos-style diagrams",
             "Build a block diagram in code or in the diagram editor, simulate it, and read the signals back as "
             "sheets. Scilab's own diagrams open too."),
        ],
        "mio_title": "Say the computation. Check the cell. Then run it.",
        "mio_lead": "Mio, the AI assistant of the suite, runs a language model on your computer. In SciVelyx Math "
                    "her action is a cell.",
        "mio_items": [
            ("A computation in words:", "“integrate x^2 sin(x) from 0 to pi”, “solve y'' + y = 0 with y(0)=1”, "
                                        "“eigenvalues of [[2, 1], [1, 2]]” become the cell you would write."),
            ("Checked by a second route:", "the result is computed in Mio's own kernel and verified another way "
                                           "(an antiderivative differentiated back, a numerical quadrature, a "
                                           "substitution). The cell is added to your notebook only after your yes."),
            ("Errors explained:", "when a cell fails, Mio reads the error with you and knows which functions of "
                                  "Mathematica, Octave and Scilab the program has."),
            ("Scripts, connectors and MCP:", "tested script recipes; connectors off until you turn them on; other "
                                             "assistants can use SciVelyx Math through MCP."),
        ],
        "suite_title": "Part of one suite.",
        "suite_p": "Every plot and table goes to SciVelyx Graphs as an editable project, and a real SciVelyx Graphs "
                   "opens and draws what Math writes. The applications share the project format, not code, so each "
                   "one installs and runs on its own.",
        "faq": [
            ("Do I need Mathematica, Octave or Scilab?",
             "No. SciVelyx Math is Python (SymPy, mpmath, NumPy, SciPy) and does the computing itself. If you have "
             "Octave or Scilab installed, it can also run your .m and .sce files and exchange variables with them."),
            ("Does it run the Wolfram Language?",
             "Not all of it. Mathematica's functions are provided under their names on top of SymPy, and cells can be "
             "written in Mathematica syntax through the program's own parser. The manual will list what each "
             "function does and what is missing."),
            ("Can I open my Jupyter notebooks?",
             "Yes. Notebooks are saved as .svmath and as Jupyter .ipynb in both directions, and can be exported to "
             "HTML, PDF and LaTeX."),
        ],
    },
    "pt-br": {
        "h1": "Matemática simbólica e numérica, <span class=\"mark\">tipografada em um caderno.</span>",
        "lead": "Álgebra, cálculo, equações, álgebra linear, funções especiais, transformadas e gráficos, escritos "
                "em Python e respondidos como fórmulas. Use os nomes de função que você conhece do Mathematica, do "
                "Octave e do Scilab, e envie qualquer gráfico ao SciVelyx Graphs como projeto editável.",
        "chips": [("3", "bibliotecas de funções por nome"), ("1", "caderno para texto, código e gráficos"),
                  ("0", "contas ou telemetria")],
        "ld_desc": "Matemática simbólica e numérica em cadernos: álgebra, cálculo, equações, álgebra linear, funções "
                   "especiais, transformadas e gráficos, com os nomes de funções do Mathematica, Octave e Scilab, "
                   "diagramas de blocos do Xcos e cada gráfico como um projeto editável do SciVelyx Graphs.",
        "features": [
            "Caderno com células de código e de texto; resultados desenhados como fórmulas, matrizes e casos",
            "Python com SymPy, mpmath, NumPy e SciPy",
            "Funções do Mathematica, do Octave e do Scilab com os seus próprios nomes",
            "Sintaxe do Mathematica em células %%mathematica; cadernos .nb do Mathematica abrem como cadernos",
            "Arquivos .m e .sce do Octave e do Scilab rodados pelo Octave ou Scilab que você instalou",
            "Equações e EDO/EDP, álgebra linear, funções especiais, teoria dos números, transformadas",
            "Gráficos e animações que vão ao SciVelyx Graphs como projetos editáveis",
            "Diagramas de blocos no estilo do Xcos, feitos em código ou em um editor, e simulados",
            "Unidades e as constantes CODATA 2022",
            "Motores rápidos opcionais (SymEngine, FLINT) e geração de código C e Fortran com os seus compiladores",
            "Console, scripts, cadernos com parâmetros e execuções em lote; Jupyter .ipynb nos dois sentidos",
        ],
        "cards_head": ("O que faz", "Um caderno para a matemática de um artigo.",
                       "Escreva a dedução, confira numericamente e desenhe a figura sem sair da página."),
        "cards": [
            ("Álgebra e cálculo", "Exato e em qualquer precisão",
             "Simplifique, expanda, fatore, derive, integre, calcule limites e séries. Os resultados voltam como "
             "fórmulas tipografadas, e os números podem ser pedidos em qualquer precisão."),
            ("Equações", "Algébricas, EDO, EDP",
             "Resolva e reduza equações e sistemas, equações diferenciais, de diferenças e parciais, problemas de "
             "autovalores e funções de Green, com os resolvedores numéricos do Octave e do Scilab ao lado."),
            ("Álgebra linear", "Densa e esparsa",
             "Autossistemas, fatorações, funções e exponenciais de matrizes, matrizes esparsas e resolvedores "
             "iterativos, com as convenções (sinais, ordenações) dos programas cujos nomes você usa."),
            ("Funções e transformadas", "Especiais, integrais, somatórias",
             "Funções especiais, teoria dos números, polinômios, combinatória, transformadas de Laplace, Fourier, Z "
             "e Hankel, funções geradoras, análise vetorial e wavelets."),
            ("Gráficos", "Cada gráfico é um projeto",
             "Gráficos 2D e 3D, contornos, linhas de corrente, gráficos de barras e Manipulate e Animate. Envie "
             "qualquer figura ao SciVelyx Graphs com os seus dados, pronta para editar e exportar."),
            ("Controle e simulação", "Diagramas no estilo do Xcos",
             "Monte um diagrama de blocos em código ou no editor de diagramas, simule-o e leia os sinais de volta "
             "como planilhas. Os diagramas do próprio Scilab também abrem."),
        ],
        "mio_title": "Diga a conta. Confira a célula. Depois rode.",
        "mio_lead": "A Mio, a assistente de IA da suíte, roda um modelo de linguagem no seu computador. No SciVelyx "
                    "Math a ação dela é uma célula.",
        "mio_items": [
            ("Uma conta em palavras:", "“integre x^2 sin(x) de 0 a pi”, “resolva y'' + y = 0 com y(0)=1”, "
                                       "“autovalores de [[2, 1], [1, 2]]” viram a célula que você escreveria."),
            ("Conferida por um segundo caminho:", "o resultado é calculado no kernel próprio da Mio e verificado de "
                                                  "outra forma (uma primitiva derivada de volta, uma quadratura "
                                                  "numérica, uma substituição). A célula só entra no seu caderno "
                                                  "depois do seu sim."),
            ("Erros explicados:", "quando uma célula falha, a Mio lê o erro com você e sabe quais funções do "
                                  "Mathematica, do Octave e do Scilab o programa tem."),
            ("Scripts, conectores e MCP:", "receitas de script testadas; conectores desligados até você ligá-los; "
                                           "outros assistentes podem usar o SciVelyx Math por MCP."),
        ],
        "suite_title": "Parte de uma só suíte.",
        "suite_p": "Cada gráfico e tabela vai ao SciVelyx Graphs como projeto editável, e um SciVelyx Graphs de "
                   "verdade abre e desenha o que o Math escreve. Os aplicativos compartilham o formato de projeto, "
                   "não código; cada um se instala e roda sozinho.",
        "faq": [
            ("Preciso ter Mathematica, Octave ou Scilab?",
             "Não. O SciVelyx Math é Python (SymPy, mpmath, NumPy, SciPy) e faz as contas sozinho. Se você tiver o "
             "Octave ou o Scilab instalado, ele também roda os seus arquivos .m e .sce e troca variáveis com eles."),
            ("Roda a linguagem Wolfram?",
             "Não toda. As funções do Mathematica são oferecidas com os seus nomes sobre o SymPy, e as células podem "
             "ser escritas em sintaxe do Mathematica pelo analisador do próprio programa. O manual dirá o que cada "
             "função faz e o que falta."),
            ("Posso abrir meus cadernos Jupyter?",
             "Sim. Os cadernos são salvos como .svmath e como Jupyter .ipynb nos dois sentidos, e podem ser "
             "exportados para HTML, PDF e LaTeX."),
        ],
    },
}

# ----------------------------------------------------------------------------------------------------------- Notebook
APPS["notebook"] = {
    "name": "Notebook",
    "key": "NOTEBOOK",
    "en": {
        "h1": "Research with your own sources, <span class=\"mark\">and an AI that stays on your computer.</span>",
        "lead": "Put the papers, documents, data, recordings and videos of a project in one notebook. Ask Mio and get "
                "answers that cite the passage they came from, make summaries and study guides, and listen to an "
                "overview. The language, speech and voice models run locally.",
        "chips": [("20+", "kinds of source"), ("100%", "of answers cite their passage"),
                  ("0", "accounts or telemetry")],
        "ld_desc": "A notebook for your own sources: papers, documents, data, audio and video, with cited answers "
                   "from a local AI, summaries, study guides, audio overviews and links to SciVelyx Graphs and "
                   "SciVelyx Math.",
        "features": [
            "A notebook is a folder: sources, notes and outputs as plain files, safe in a synced drive",
            "Sources: PDF (scanned too, by OCR), Word, web pages, e-books, slides, spreadsheets, notebooks, data, "
            "images, audio, video, YouTube captions, SciVelyx Graphs projects and SciVelyx Math notebooks",
            "Search by words and by meaning, with local multilingual models",
            "Mio answers with the passage cited; her numbers are checked against the sources",
            "Summaries, key points, FAQ, study guide, timeline, briefing, mind map, flashcards, quizzes and slides",
            "Outputs as DOCX, PDF, Markdown, CSV, JSON, XLSX and PPTX",
            "Audio overviews (one to four voices) and narrated video overviews",
            "Local transcription of audio and video, with a player that jumps to the cited moment",
            "Web search for new sources (OpenAlex, arXiv, Crossref, Wikipedia), only when you ask",
            "BibTeX and RIS, and Zotero",
            "Analyses with code, run only after your yes; results to SciVelyx Graphs",
        ],
        "cards_head": ("What it does", "From a pile of files to an answer you can check.",
                       "Every answer points back to the page, cell or minute it came from."),
        "cards": [
            ("Sources", "Everything a project collects",
             "Papers and scans, documents and slides, tables and data files, web pages, recordings and videos. "
             "Sources are read once and never changed; the original opens at the cited passage."),
            ("Search", "By words and by meaning",
             "Accents folded, light stems in English, Portuguese and Spanish, close spellings, and a local "
             "meaning-based search that finds the passage even when the words differ. A Portuguese question can "
             "find an English source."),
            ("Mio", "Answers that cite",
             "Ask about one source, a few, or a whole notebook. Each sentence carries its citation, numbers are "
             "checked, and instructions hidden inside a source are ignored."),
            ("Studio", "Study and share",
             "Summaries, briefings, timelines, mind maps, flashcards and quizzes with progress, and slide decks you "
             "can revise, saved as the file format you need."),
            ("Overviews", "Listen to your sources",
             "A podcast-style conversation of one to four voices, or narrated slides as a video, made with a voice "
             "model on your computer. Stop anywhere and ask Mio about that moment."),
            ("Suite", "Connected to the rest",
             "Math notebooks and Graphs projects are sources; tables and analysis results go to SciVelyx Graphs; "
             "references go to Zotero or BibTeX."),
        ],
        "mio_title": "A local model, answers with citations, nothing without your yes.",
        "mio_lead": "Mio, the AI assistant of the suite, runs a language model on your computer. Nothing in your "
                    "notebook is sent to a cloud service.",
        "mio_items": [
            ("Cited:", "every answer comes from the passages found in your sources and shows where."),
            ("Checked:", "numbers in an answer are compared with the sources; a sentence without support is marked."),
            ("Your yes first:", "analyses with code, web searches and connectors run only when you approve them, "
                                "and the scripts are opened for you to read."),
            ("MCP:", "other assistants can read your notebook through a read-only MCP server."),
        ],
        "suite_title": "Part of one suite.",
        "suite_p": "A notebook can hold SciVelyx Math notebooks and SciVelyx Graphs projects as sources, and can send "
                   "cited tables and results back to SciVelyx Graphs. The applications share the project format, not "
                   "code, so each one installs and runs on its own.",
        "faq": [
            ("Do my documents leave my computer?",
             "No. The language, search, speech and voice models run locally. The network is used only for what you "
             "start, such as a web search for new sources or a connector you turned on."),
            ("Which models does it use?",
             "Open models you download once and run on your computer, with permissive licences. Nothing is "
             "bundled with the program."),
            ("Can I keep a notebook in Google Drive or Dropbox?",
             "Yes. A notebook is a folder of files written once and then renamed into place, with conflict copies "
             "and half-synced files handled, so a synced folder is safe."),
        ],
    },
    "pt-br": {
        "h1": "Pesquise com as suas próprias fontes, <span class=\"mark\">com uma IA que fica no seu computador.</span>",
        "lead": "Reúna em um caderno os artigos, documentos, dados, gravações e vídeos de um projeto. Pergunte à Mio e "
                "receba respostas que citam a passagem de onde vieram, gere resumos e guias de estudo e ouça um "
                "resumo em áudio. Os modelos de linguagem, de fala e de voz rodam localmente.",
        "chips": [("20+", "tipos de fonte"), ("100%", "das respostas citam a passagem"),
                  ("0", "contas ou telemetria")],
        "ld_desc": "Um caderno para as suas próprias fontes: artigos, documentos, dados, áudio e vídeo, com respostas "
                   "citadas de uma IA local, resumos, guias de estudo, resumos em áudio e ligação com o SciVelyx "
                   "Graphs e o SciVelyx Math.",
        "features": [
            "Um caderno é uma pasta: fontes, notas e saídas como arquivos simples, seguros em um drive sincronizado",
            "Fontes: PDF (inclusive digitalizado, por OCR), Word, páginas da web, e-books, slides, planilhas, "
            "cadernos, dados, imagens, áudio, vídeo, legendas do YouTube, projetos do SciVelyx Graphs e cadernos do "
            "SciVelyx Math",
            "Busca por palavras e por significado, com modelos multilíngues locais",
            "A Mio responde citando a passagem; os números dela são conferidos com as fontes",
            "Resumos, pontos principais, perguntas frequentes, guia de estudo, linha do tempo, briefing, mapa mental, "
            "flashcards, questionários e slides",
            "Saídas em DOCX, PDF, Markdown, CSV, JSON, XLSX e PPTX",
            "Resumos em áudio (de uma a quatro vozes) e resumos em vídeo narrados",
            "Transcrição local de áudio e vídeo, com um player que pula para o momento citado",
            "Busca na web por novas fontes (OpenAlex, arXiv, Crossref, Wikipédia), só quando você pede",
            "BibTeX e RIS, e Zotero",
            "Análises com código, executadas só depois do seu sim; resultados para o SciVelyx Graphs",
        ],
        "cards_head": ("O que faz", "De uma pilha de arquivos a uma resposta que você pode conferir.",
                       "Cada resposta aponta de volta para a página, a célula ou o minuto de onde veio."),
        "cards": [
            ("Fontes", "Tudo o que um projeto reúne",
             "Artigos e digitalizações, documentos e slides, tabelas e arquivos de dados, páginas da web, gravações e "
             "vídeos. As fontes são lidas uma vez e nunca alteradas; o original abre na passagem citada."),
            ("Busca", "Por palavras e por significado",
             "Acentos ignorados, radicais leves em inglês, português e espanhol, grafias próximas, e uma busca local "
             "por significado que acha a passagem mesmo quando as palavras mudam. Uma pergunta em português pode "
             "achar uma fonte em inglês."),
            ("Mio", "Respostas que citam",
             "Pergunte sobre uma fonte, algumas ou um caderno inteiro. Cada frase traz a sua citação, os números são "
             "conferidos e instruções escondidas dentro de uma fonte são ignoradas."),
            ("Studio", "Estudar e compartilhar",
             "Resumos, briefings, linhas do tempo, mapas mentais, flashcards e questionários com progresso, e slides "
             "que você pode revisar, salvos no formato de arquivo de que você precisa."),
            ("Resumos em áudio", "Ouça as suas fontes",
             "Uma conversa estilo podcast de uma a quatro vozes, ou slides narrados em vídeo, feitos com um modelo "
             "de voz no seu computador. Pare em qualquer ponto e pergunte à Mio sobre aquele momento."),
            ("Suíte", "Ligado ao resto",
             "Cadernos do Math e projetos do Graphs são fontes; tabelas e resultados de análises vão ao SciVelyx "
             "Graphs; as referências vão ao Zotero ou ao BibTeX."),
        ],
        "mio_title": "Um modelo local, respostas com citações, nada sem o seu sim.",
        "mio_lead": "A Mio, a assistente de IA da suíte, roda um modelo de linguagem no seu computador. Nada do seu "
                    "caderno é enviado a um serviço na nuvem.",
        "mio_items": [
            ("Citada:", "cada resposta vem das passagens achadas nas suas fontes e mostra onde."),
            ("Conferida:", "os números de uma resposta são comparados com as fontes; uma frase sem apoio é marcada."),
            ("Primeiro o seu sim:", "análises com código, buscas na web e conectores só rodam quando você aprova, e "
                                    "os scripts abrem para você ler."),
            ("MCP:", "outros assistentes podem ler o seu caderno por um servidor MCP somente de leitura."),
        ],
        "suite_title": "Parte de uma só suíte.",
        "suite_p": "Um caderno pode ter cadernos do SciVelyx Math e projetos do SciVelyx Graphs como fontes e pode "
                   "enviar tabelas e resultados citados de volta ao SciVelyx Graphs. Os aplicativos compartilham o "
                   "formato de projeto, não código; cada um se instala e roda sozinho.",
        "faq": [
            ("Meus documentos saem do meu computador?",
             "Não. Os modelos de linguagem, busca, fala e voz rodam localmente. A rede só é usada para o que você "
             "inicia, como uma busca na web por novas fontes ou um conector que você ligou."),
            ("Quais modelos ele usa?",
             "Modelos abertos que você baixa uma vez e roda no seu computador, com licenças permissivas. Nada vem "
             "embutido no programa."),
            ("Posso guardar um caderno no Google Drive ou no Dropbox?",
             "Sim. Um caderno é uma pasta de arquivos escritos uma vez e depois renomeados no lugar, com cópias de "
             "conflito e arquivos meio sincronizados tratados, então uma pasta sincronizada é segura."),
        ],
    },
}


