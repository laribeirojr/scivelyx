#!/usr/bin/env python3
"""The Installation and Questions pages of the SciVelyx DFT and SciVelyx Math manuals (English and Portuguese).
These pages exist only on the website; the other pages come from the applications' repositories (import_guides.py).

    python extra_pages.py SITE_REPO
"""
import sys
from pathlib import Path

SITE = Path(sys.argv[1])

PAGES = {}

PAGES[("dft", "en", "install")] = r"""# Installation

SciVelyx DFT runs on Windows 10 and 11 (64-bit), macOS 11 or later (Apple silicon and Intel) and Linux x86_64. The
program stands alone: it needs no other SciVelyx application. To edit the results as graphs, install SciVelyx Graphs
as well (its own installer); **Calculation ▸ Send the results to SciVelyx Graphs** (Ctrl+G) then opens them there.
Trajectories go to SciVelyx MD in the same way (Ctrl+M).

The installers of version {{DFT_VERSION}} are being prepared. When they are published, the
[page of SciVelyx DFT]({{ROOT}}dft/#download) links them; until then the files below are what they will be.

| System | File | Notes |
|---|---|---|
| Windows | `SciVelyx-DFT-<version>-windows-x64-setup.exe` | Installs for your user without administrator rights (or for all users). Start menu, optional desktop icon, optional `scivelyx-dft` on the PATH, “Open with” for inputs, outputs and structures, uninstaller. |
| Windows, no installation | `SciVelyx-DFT-<version>-windows-x64-portable.zip` | Unzip anywhere and run `SciVelyx-DFT.exe`. |
| macOS, Apple silicon | `SciVelyx-DFT-<version>-macos-arm64.dmg` | M1, M2, M3, M4… |
| macOS, Intel | `SciVelyx-DFT-<version>-macos-x86_64.dmg` | |
| Linux | `SciVelyx-DFT-<version>-linux-x86_64.AppImage` | One file for most distributions. |
| Linux, plain folder | `SciVelyx-DFT-<version>-linux-x86_64.tar.gz` | No FUSE needed. |

Every release publishes `SHA256SUMS.txt` with the checksums of its files.

## Windows

1. Run the `…-setup.exe`.
2. The test builds are not code-signed yet. If Windows SmartScreen says “Windows protected your PC”, click
   **More info → Run anyway**.
3. Open SciVelyx DFT from the Start menu. To remove it: Settings → Apps.

## macOS

1. Open the `.dmg` and drag **SciVelyx DFT** onto **Applications**.
2. The test builds are not signed with an Apple Developer ID yet. The first time, Control-click (or right-click) the
   app in Applications and choose **Open**, then **Open** again. On macOS 15 and later, if that is not offered:
   System Settings → **Privacy & Security** → **Open Anyway**.

## Linux

- **AppImage:** `chmod +x SciVelyx-DFT-*.AppImage`, then run it. Older distributions need the FUSE 2 package
  (`libfuse2` on Debian and Ubuntu, `fuse-libs` on Fedora); without FUSE, use the tar.gz.
- **tar.gz:** unpack it and run `SciVelyx-DFT/SciVelyx-DFT`; the command line is `SciVelyx-DFT/scivelyx-dft`.
- The AppImage also runs the command line: `./SciVelyx-DFT-*.AppImage scivelyx-dft versions`.

## Check the installation

```bash
scivelyx-dft --version
scivelyx-dft versions      # every library inside the program
```

## Programs you may add

Reading, editing and analysing files needs nothing else. A few things use programs you install yourself:

| Program | For |
|---|---|
| SIESTA, Quantum ESPRESSO, VASP, CASTEP, FHI-aims, CP2K, ABACUS | running calculations from the window; **Run ▸ Programs of the codes** finds them or lets you choose them |
| A queue (Slurm, PBS, Torque) and ssh | submitting runs to a cluster or another computer |
| A local language model (downloaded from Mio's panel, or Ollama, LM Studio, llama-server) | Mio's answers in your own words; without a model Mio answers by her rules |

The program needs no account and sends nothing anywhere. The network is used only for what you start, such as
structures from the web or a connector of Mio you switched on.
"""

PAGES[("dft", "pt-br", "install")] = r"""# Instalação

O SciVelyx DFT roda no Windows 10 e 11 (64 bits), no macOS 11 ou mais novo (Apple silicon e Intel) e no Linux
x86_64. O programa é independente: não precisa de nenhuma outra aplicação SciVelyx. Para editar os resultados como
gráficos, instale também o SciVelyx Graphs (instalador próprio); **Calculation ▸ Send the results to SciVelyx Graphs**
(Ctrl+G) os abre lá. As trajetórias vão para o SciVelyx MD do mesmo jeito (Ctrl+M).

Os instaladores da versão {{DFT_VERSION}} estão em preparação. Quando forem publicados, a
[página do SciVelyx DFT]({{ROOT}}dft/#download) terá os links; até lá, os arquivos abaixo são os que virão.

| Sistema | Arquivo | Observações |
|---|---|---|
| Windows | `SciVelyx-DFT-<versão>-windows-x64-setup.exe` | Instala para o seu usuário sem direitos de administrador (ou para todos). Menu Iniciar, ícone opcional na área de trabalho, `scivelyx-dft` opcional no PATH, “Abrir com” para inputs, outputs e estruturas, desinstalador. |
| Windows, sem instalar | `SciVelyx-DFT-<versão>-windows-x64-portable.zip` | Descompacte em qualquer pasta e rode `SciVelyx-DFT.exe`. |
| macOS, Apple silicon | `SciVelyx-DFT-<versão>-macos-arm64.dmg` | M1, M2, M3, M4… |
| macOS, Intel | `SciVelyx-DFT-<versão>-macos-x86_64.dmg` | |
| Linux | `SciVelyx-DFT-<versão>-linux-x86_64.AppImage` | Um arquivo para a maioria das distribuições. |
| Linux, pasta simples | `SciVelyx-DFT-<versão>-linux-x86_64.tar.gz` | Não precisa de FUSE. |

Cada versão publica `SHA256SUMS.txt` com as somas de verificação dos seus arquivos.

## Windows

1. Rode o `…-setup.exe`.
2. As versões de teste ainda não têm assinatura de código. Se o Windows SmartScreen disser “O Windows protegeu o
   computador”, clique em **Mais informações → Executar assim mesmo**.
3. Abra o SciVelyx DFT pelo menu Iniciar. Para remover: Configurações → Aplicativos.

## macOS

1. Abra o `.dmg` e arraste o **SciVelyx DFT** para **Aplicativos**.
2. As versões de teste ainda não são assinadas com um Apple Developer ID. Na primeira vez, clique com Control (ou com
   o botão direito) no app em Aplicativos e escolha **Abrir**, e depois **Abrir** de novo. No macOS 15 ou mais novo,
   se isso não aparecer: Ajustes do Sistema → **Privacidade e Segurança** → **Abrir Mesmo Assim**.

## Linux

- **AppImage:** `chmod +x SciVelyx-DFT-*.AppImage` e depois execute. Distribuições mais antigas precisam do pacote
  FUSE 2 (`libfuse2` no Debian e no Ubuntu, `fuse-libs` no Fedora); sem FUSE, use o tar.gz.
- **tar.gz:** descompacte e rode `SciVelyx-DFT/SciVelyx-DFT`; a linha de comando é `SciVelyx-DFT/scivelyx-dft`.
- O AppImage também roda a linha de comando: `./SciVelyx-DFT-*.AppImage scivelyx-dft versions`.

## Conferir a instalação

```bash
scivelyx-dft --version
scivelyx-dft versions      # todas as bibliotecas dentro do programa
```

## Programas que você pode acrescentar

Ler, editar e analisar arquivos não precisa de mais nada. Algumas funções usam programas que você mesmo instala:

| Programa | Para |
|---|---|
| SIESTA, Quantum ESPRESSO, VASP, CASTEP, FHI-aims, CP2K, ABACUS | rodar cálculos pela janela; **Run ▸ Programs of the codes** os encontra ou deixa você escolhê-los |
| Uma fila (Slurm, PBS, Torque) e ssh | enviar rodadas para um cluster ou outro computador |
| Um modelo de linguagem local (baixado pelo painel da Mio, ou Ollama, LM Studio, llama-server) | respostas da Mio com as suas palavras; sem modelo, a Mio responde pelas suas regras |

O programa não precisa de conta e não envia nada a lugar nenhum. A rede só é usada para o que você inicia, como
estruturas da web ou um conector da Mio que você ligou.
"""

PAGES[("dft", "en", "faq")] = r"""# Questions and answers

**Does SciVelyx DFT include the DFT codes?**
No. It reads and writes their files and analyses their results; to run a calculation from the window, install the
code as usual and choose it in **Run ▸ Programs of the codes**.

**Which codes does it support?**
SIESTA, Quantum ESPRESSO (pw.x and its other programs), VASP, CASTEP, FHI-aims, CP2K and ABACUS: their inputs, their
outputs, and the files of their post-processing programs.

**Do I need SciVelyx Graphs?**
No: every result has its table and graph in SciVelyx DFT. To edit the graphs, install SciVelyx Graphs (its own
installer): Ctrl+G saves the result as a `*.scivelyx.json` project and opens it there.

**My input has a keyword SciVelyx DFT does not know.**
It is kept, shown as a note and never removed. The keyword tables come from the codes themselves where they can be
read (QE's PWgui files, CP2K's own schema), so a newer version of your code can add names.

**A form edit changed the layout of my input.**
The keywords and values stay the same; comments of the edited lines and the layout of namelists follow SciVelyx DFT's
style. Edit the text directly to keep your own layout.

**Can Mio send my files somewhere?**
No. Mio's language model runs on your computer; connectors are off until you switch them on, and each call is
confirmed and recorded.

**Where do I report a problem?**
In the downloads repository of SciVelyx DFT, when it is published; until then, to the author.
"""

PAGES[("dft", "pt-br", "faq")] = r"""# Perguntas e respostas

**O SciVelyx DFT inclui os códigos de DFT?**
Não. Ele lê e escreve os arquivos deles e analisa os resultados; para rodar um cálculo pela janela, instale o código
como de costume e escolha-o em **Run ▸ Programs of the codes**.

**Quais códigos ele suporta?**
SIESTA, Quantum ESPRESSO (pw.x e os outros programas), VASP, CASTEP, FHI-aims, CP2K e ABACUS: os inputs, os outputs e
os arquivos dos programas de pós-processamento deles.

**Preciso do SciVelyx Graphs?**
Não: cada resultado tem a sua tabela e o seu gráfico no SciVelyx DFT. Para editar os gráficos, instale o SciVelyx
Graphs (instalador próprio): Ctrl+G salva o resultado como um projeto `*.scivelyx.json` e o abre lá.

**Meu input tem uma palavra-chave que o SciVelyx DFT não conhece.**
Ela é mantida, aparece como observação e nunca é removida. As tabelas de palavras-chave vêm dos próprios códigos
quando podem ser lidas (os arquivos do PWgui do QE, o esquema do próprio CP2K), então uma versão mais nova do seu
código pode acrescentar nomes.

**Uma edição pelo formulário mudou o leiaute do meu input.**
As palavras-chave e os valores continuam os mesmos; os comentários das linhas editadas e o leiaute das namelists
seguem o estilo do SciVelyx DFT. Edite o texto diretamente para manter o seu leiaute.

**A Mio pode enviar meus arquivos para algum lugar?**
Não. O modelo de linguagem da Mio roda no seu computador; os conectores ficam desligados até você ligá-los, e cada
chamada é confirmada e registrada.

**Onde relato um problema?**
No repositório de downloads do SciVelyx DFT, quando ele for publicado; até lá, ao autor.
"""

PAGES[("math", "en", "install")] = r"""# Installation

SciVelyx Math runs on Windows 10 and 11 (64-bit), macOS 11 or later (Apple silicon and Intel) and Linux x86_64. The
program stands alone: it needs no other SciVelyx application. To edit graphs and tables, install SciVelyx Graphs as
well (its own installer); the **Send to SciVelyx Graphs** button under each graph then opens it there.

The installers of SciVelyx Math are being prepared. They follow the other applications of the suite: an installer and
a portable zip for Windows, a disk image for Apple silicon and one for Intel Macs, an AppImage and a tar.gz for Linux,
with `SHA256SUMS.txt`. When they are published, the [page of SciVelyx Math]({{ROOT}}math/#download) links them and this
page lists their files.

## Windows

1. Run the installer.
2. The test builds are not code-signed yet. If Windows SmartScreen says “Windows protected your PC”, click
   **More info → Run anyway**.
3. Open SciVelyx Math from the Start menu. To remove it: Settings → Apps.

## macOS

1. Open the `.dmg` and drag **SciVelyx Math** onto **Applications**.
2. The first time, Control-click (or right-click) the app in Applications and choose **Open**, then **Open** again.
   On macOS 15 and later, if that is not offered: System Settings → **Privacy & Security** → **Open Anyway**.

## Linux

- **AppImage:** make it executable (`chmod +x`), then run it. Without FUSE, use the tar.gz.
- **tar.gz:** unpack it and run the program in the folder.

## Check the installation

```bash
scivelyx-math --version
scivelyx-math selftest     # computes a few results and checks the installation
```

## Programs you may add

SciVelyx Math does its mathematics itself. A few things use programs you install yourself:

| Program | For |
|---|---|
| GNU Octave, Scilab | `%%octave` and `%%scilab` cells, `.m` and `.sce` files, Scilab's own Xcos files |
| A C compiler and gfortran | compiling the C and Fortran code generated from formulas |
| A local language model (downloaded from Mio's panel, or Ollama, LM Studio, llama-server) | Mio's answers in your own words |

The program needs no account and sends nothing anywhere.
"""

PAGES[("math", "pt-br", "install")] = r"""# Instalação

O SciVelyx Math roda no Windows 10 e 11 (64 bits), no macOS 11 ou mais novo (Apple silicon e Intel) e no Linux
x86_64. O programa é independente: não precisa de nenhuma outra aplicação SciVelyx. Para editar gráficos e tabelas,
instale também o SciVelyx Graphs (instalador próprio); o botão **Send to SciVelyx Graphs** abaixo de cada gráfico o
abre lá.

Os instaladores do SciVelyx Math estão em preparação. Eles seguem os outros aplicativos da suíte: um instalador e um
zip portátil para Windows, uma imagem de disco para Macs com Apple silicon e outra para Intel, um AppImage e um tar.gz
para Linux, com `SHA256SUMS.txt`. Quando forem publicados, a [página do SciVelyx Math]({{ROOT}}math/#download) terá os
links e esta página listará os arquivos.

## Windows

1. Rode o instalador.
2. As versões de teste ainda não têm assinatura de código. Se o Windows SmartScreen disser “O Windows protegeu o
   computador”, clique em **Mais informações → Executar assim mesmo**.
3. Abra o SciVelyx Math pelo menu Iniciar. Para remover: Configurações → Aplicativos.

## macOS

1. Abra o `.dmg` e arraste o **SciVelyx Math** para **Aplicativos**.
2. Na primeira vez, clique com Control (ou com o botão direito) no app em Aplicativos e escolha **Abrir**, e depois
   **Abrir** de novo. No macOS 15 ou mais novo, se isso não aparecer: Ajustes do Sistema → **Privacidade e
   Segurança** → **Abrir Mesmo Assim**.

## Linux

- **AppImage:** torne-o executável (`chmod +x`) e execute. Sem FUSE, use o tar.gz.
- **tar.gz:** descompacte e rode o programa da pasta.

## Conferir a instalação

```bash
scivelyx-math --version
scivelyx-math selftest     # calcula alguns resultados e confere a instalação
```

## Programas que você pode acrescentar

O SciVelyx Math faz a matemática sozinho. Algumas funções usam programas que você mesmo instala:

| Programa | Para |
|---|---|
| GNU Octave, Scilab | células `%%octave` e `%%scilab`, arquivos `.m` e `.sce`, arquivos do Xcos do próprio Scilab |
| Um compilador C e o gfortran | compilar o código C e Fortran gerado a partir de fórmulas |
| Um modelo de linguagem local (baixado pelo painel da Mio, ou Ollama, LM Studio, llama-server) | respostas da Mio com as suas palavras |

O programa não precisa de conta e não envia nada a lugar nenhum.
"""

PAGES[("math", "en", "faq")] = r"""# Questions and answers

**Do I need Mathematica, Octave or Scilab?**
No. SciVelyx Math is Python (SymPy, mpmath, NumPy, SciPy) and computes by itself; the functions of the three
programs are there under their own names. Octave and Scilab are used only for `%%octave` and `%%scilab` cells and
for running `.m` and `.sce` files, if you have them installed.

**Does it run the Wolfram Language?**
Not all of it. Mathematica's functions are provided under their names on top of SymPy, and a cell can be written in
Mathematica's syntax after `%%mathematica`, read by the program's own parser. Mio can say whether a function is there
and how complete it is.

**Can I open my Jupyter notebooks?**
Yes: `.ipynb` files open as notebooks and notebooks can be saved as `.ipynb`. Notebooks export to HTML, PDF and LaTeX.

**Why does a cell give a different form from Mathematica?**
The symbolic engine is SymPy, which may write an equivalent result in another form. `simplify`, `mma.FullSimplify`
or `N(…)` usually bring it to the form you expect; numbers can be asked for at any precision.

**A cell runs for ever.**
**Kernel ▸ Interrupt** (or the toolbar button) stops it; the variables of the earlier cells stay. **Restart** starts a
clean kernel.

**Can Mio send my notebooks somewhere?**
No. Mio's language model runs on your computer; connectors are off until you switch them on.
"""

PAGES[("math", "pt-br", "faq")] = r"""# Perguntas e respostas

**Preciso do Mathematica, do Octave ou do Scilab?**
Não. O SciVelyx Math é Python (SymPy, mpmath, NumPy, SciPy) e calcula sozinho; as funções dos três programas estão lá
com os seus próprios nomes. O Octave e o Scilab só são usados nas células `%%octave` e `%%scilab` e para rodar arquivos
`.m` e `.sce`, se você os tiver instalados.

**Ele roda a linguagem Wolfram?**
Não toda. As funções do Mathematica são oferecidas com os seus nomes sobre o SymPy, e uma célula pode ser escrita na
sintaxe do Mathematica depois de `%%mathematica`, lida pelo analisador do próprio programa. A Mio pode dizer se uma
função existe e quão completa ela é.

**Posso abrir meus cadernos Jupyter?**
Sim: arquivos `.ipynb` abrem como cadernos, e os cadernos podem ser salvos como `.ipynb`. Os cadernos são exportados
para HTML, PDF e LaTeX.

**Por que uma célula dá uma forma diferente da do Mathematica?**
O motor simbólico é o SymPy, que pode escrever um resultado equivalente de outra forma. `simplify`,
`mma.FullSimplify` ou `N(…)` costumam levá-lo à forma esperada; os números podem ser pedidos em qualquer precisão.

**Uma célula não termina nunca.**
**Kernel ▸ Interrupt** (ou o botão da barra de ferramentas) a interrompe; as variáveis das células anteriores ficam.
**Restart** inicia um kernel limpo.

**A Mio pode enviar meus cadernos para algum lugar?**
Não. O modelo de linguagem da Mio roda no seu computador; os conectores ficam desligados até você ligá-los.
"""

for (app, lang, slug), text in PAGES.items():
    out = SITE / "content" / (app if lang == "en" else f"pt-br/{app}") / f"{slug}.md"
    out.write_text(text.lstrip("\n"), encoding="utf-8")
    print("wrote", out.relative_to(SITE))
