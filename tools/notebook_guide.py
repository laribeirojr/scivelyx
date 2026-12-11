#!/usr/bin/env python3
"""The user manual of SciVelyx Notebook (English and Portuguese) and its screenshots, for the website.

    python notebook_guide.py SITE_REPO NOTEBOOK_SOURCE

Written from the program (menus, buttons and commands of src/scivelyx_notebook at 0.10.0) and its documents; the
screenshots are those of docs/screenshots, taken from the real window (sample data marked ILLUSTRATIVE).
"""
import sys
from pathlib import Path

from PIL import Image

SITE, SRC = Path(sys.argv[1]), Path(sys.argv[2])

SHOTS = {"v0.10.0_installed_linux": "window", "v0.1.0_welcome": "welcome", "v0.3.0_viewer_light": "viewer",
         "v0.1.0_window_light": "search", "v0.5.0_meaning_light": "meaning", "v0.4.1_mio_light": "mio",
         "v0.6.0_studio_light": "studio", "v0.7.0_audio_light": "audio", "v0.8.0_audio_overview_light":
         "audio-overview", "v0.9.0_analysis_light": "analysis", "v0.9.0_library_light": "library"}
out = SITE / "site" / "assets" / "notebook"
out.mkdir(parents=True, exist_ok=True)
for src, dst in SHOTS.items():
    Image.open(SRC / "docs" / "screenshots" / f"{src}.png").convert("RGB").save(out / f"{dst}.webp", quality=82,
                                                                               method=6)


def fig(name, cap):
    return f"![{cap}]({{{{AROOT}}}}assets/notebook/{name}.webp)"


P = {}

# ------------------------------------------------------------------------------------------------------------ index
P["en", "index"] = f"""# SciVelyx Notebook

SciVelyx Notebook is a research notebook: you collect the sources of a project — papers, documents, web pages, data,
recordings and videos — and search them, ask about them and write from them, with every answer pointing to the
passage it came from. It is part of the SciVelyx Suite. Everything runs on your computer: the language, search,
speech and voice models too.

A notebook is a folder of plain files. Sources are read once and never changed, notes are one file each, and the
folder is safe in Google Drive, Dropbox or OneDrive.

## The window

{fig("window", "The window: the sources on the left, search and the source text in the middle, notes on the right.")}

- **Sources** (left): the sources of the notebook, each with its kind and number of passages. The ticked sources are
  the ones search and Mio use. *Add file*, *Web address*, *Paste text* and *Remove source* are under the list; right-
  click a source for *Folder and tags…*, *Open the original file*, *Read the page again* and *Insights of this source*.
- **Search** and **Source text** (middle): the search results with their citations, and the text of a source with
  the cited passage highlighted.
- **Notes** (right): your notes. *New*, *Save*, *Delete*, *Combine selected* and *Note as source*.
- **Mio** and **Studio** (docks on the right): the assistant and the outputs made from the sources.

## Menus

- **File**: New notebook (Ctrl+N), Open notebook (Ctrl+O), Add file (Ctrl+Shift+O), Add web address, Add pasted
  text, Add sources from another notebook, Find sources on the web, Retry the items that failed, Notebook library,
  Check synchronisation (Google Drive), References and Zotero, Send table to SciVelyx Graphs, Export notebook (Ctrl+E).
- **View**: light and dark themes.
- **Mio**: Ask Mio, Language model, Meaning search, Speech to text, Connectors, SciVelyx Notebook as an MCP server.
- **Studio**: Show the Studio, Transformations, Voices.
- **Help**: About SciVelyx Notebook.

## Starting

The first window offers *New notebook* and *Open notebook*, with the notebooks you opened lately.

{fig("welcome", "The first window, with the recent notebooks.")}

Create a notebook, add a few sources (see [Sources]({{{{ROOT}}}}notebook/docs/sources/)) and type a question in the
search box. Without any model the search already works; Mio answers in full sentences once a language model is
chosen ([Models on your computer]({{{{ROOT}}}}notebook/docs/models/)).
"""

P["pt-br", "index"] = f"""# SciVelyx Notebook

O SciVelyx Notebook é um caderno de pesquisa: você reúne as fontes de um projeto — artigos, documentos, páginas da
web, dados, gravações e vídeos — e as pesquisa, pergunta sobre elas e escreve a partir delas, com cada resposta
apontando para a passagem de onde veio. Faz parte da SciVelyx Suite. Tudo roda no seu computador, inclusive os
modelos de linguagem, de busca, de fala e de voz.

Um caderno é uma pasta de arquivos simples. As fontes são lidas uma vez e nunca alteradas, cada nota é um arquivo, e
a pasta pode ficar no Google Drive, no Dropbox ou no OneDrive.

## A janela

{fig("window", "A janela: as fontes à esquerda, a busca e o texto da fonte no meio, as notas à direita.")}

- **Sources** (à esquerda): as fontes do caderno, cada uma com o tipo e o número de passagens. As fontes marcadas são
  as que a busca e a Mio usam. *Add file*, *Web address*, *Paste text* e *Remove source* ficam abaixo da lista; o
  botão direito sobre uma fonte oferece *Folder and tags…*, *Open the original file*, *Read the page again* e
  *Insights of this source*.
- **Search** e **Source text** (no meio): os resultados da busca com as citações, e o texto de uma fonte com a
  passagem citada em destaque.
- **Notes** (à direita): as suas notas. *New*, *Save*, *Delete*, *Combine selected* e *Note as source*.
- **Mio** e **Studio** (painéis à direita): a assistente e as saídas feitas a partir das fontes.

## Menus

- **File**: New notebook (Ctrl+N), Open notebook (Ctrl+O), Add file (Ctrl+Shift+O), Add web address, Add pasted
  text, Add sources from another notebook, Find sources on the web, Retry the items that failed, Notebook library,
  Check synchronisation (Google Drive), References and Zotero, Send table to SciVelyx Graphs, Export notebook (Ctrl+E).
- **View**: temas claro e escuro.
- **Mio**: Ask Mio, Language model, Meaning search, Speech to text, Connectors, SciVelyx Notebook as an MCP server.
- **Studio**: Show the Studio, Transformations, Voices.
- **Help**: About SciVelyx Notebook.

## Começando

A primeira janela oferece *New notebook* e *Open notebook*, com os cadernos abertos recentemente.

{fig("welcome", "A primeira janela, com os cadernos recentes.")}

Crie um caderno, adicione algumas fontes (veja [Fontes]({{{{ROOT}}}}notebook/docs/sources/)) e digite uma pergunta na
caixa de busca. Sem nenhum modelo a busca já funciona; a Mio responde com frases completas quando um modelo de
linguagem é escolhido ([Modelos no seu computador]({{{{ROOT}}}}notebook/docs/models/)).
"""

# ---------------------------------------------------------------------------------------------------------- install
P["en", "install"] = """# Installation

SciVelyx Notebook runs on Windows 10 and 11 (64-bit), macOS 11 or later (Apple silicon and Intel) and Linux x86_64.
It stands alone: it needs no other SciVelyx application. SciVelyx Graphs and SciVelyx Math, if installed, open the
tables and notebooks sent to them.

The installers of version {{NOTEBOOK_VERSION}} are being prepared. When they are published, the
[page of SciVelyx Notebook]({{ROOT}}notebook/#download) links them; until then the files below are what they will be.

| System | File | Notes |
|---|---|---|
| Windows | `SciVelyx-Notebook-<version>-windows-x64-setup.exe` | Installs for your user without administrator rights (or for all users). Start menu, optional desktop icon and PATH, uninstaller. |
| Windows, no installation | `SciVelyx-Notebook-<version>-windows-x64-portable.zip` | Unzip anywhere and run the program. |
| macOS | `SciVelyx-Notebook-<version>-macos-arm64.dmg`, `…-macos-x86_64.dmg` | Apple silicon and Intel. |
| Linux | `SciVelyx-Notebook-<version>-linux-x86_64.tar.gz`, `….AppImage` | The tar.gz carries `install.sh`. |

## Windows

1. Run the `…-setup.exe`. The licence is shown first.
2. The test builds are not code-signed yet. If Windows SmartScreen says “Windows protected your PC”, click
   **More info → Run anyway**.

## macOS

1. Open the `.dmg` and drag **SciVelyx Notebook** onto **Applications**.
2. The first time, Control-click the app and choose **Open**, then **Open** again. On macOS 15 and later, if that is
   not offered: System Settings → **Privacy & Security** → **Open Anyway**.

## Linux

Unpack the tar.gz and run `./install.sh` in its folder: it adds the menu entry and the `scivelyx-notebook` command in
`~/.local/bin`, without root. `./install.sh --remove` undoes it. The AppImage runs as it is (`chmod +x` first).

## Check the installation

```bash
scivelyx-notebook selftest
```

## What comes later, from the program

The models are not inside the installers. Each is downloaded once, after your yes, from the program (Mio menu) or the
command line: the language model of Mio, the meaning-search model, the speech-to-text model and the voices. See
[Models on your computer]({{ROOT}}notebook/docs/models/). ffmpeg is needed for audio and video sources.
"""

P["pt-br", "install"] = """# Instalação

O SciVelyx Notebook roda no Windows 10 e 11 (64 bits), no macOS 11 ou mais novo (Apple silicon e Intel) e no Linux
x86_64. É independente: não precisa de nenhuma outra aplicação SciVelyx. O SciVelyx Graphs e o SciVelyx Math, se
instalados, abrem as tabelas e os cadernos enviados a eles.

Os instaladores da versão {{NOTEBOOK_VERSION}} estão em preparação. Quando forem publicados, a
[página do SciVelyx Notebook]({{ROOT}}notebook/#download) terá os links; até lá, os arquivos abaixo são os que virão.

| Sistema | Arquivo | Observações |
|---|---|---|
| Windows | `SciVelyx-Notebook-<versão>-windows-x64-setup.exe` | Instala para o seu usuário sem direitos de administrador (ou para todos). Menu Iniciar, ícone e PATH opcionais, desinstalador. |
| Windows, sem instalar | `SciVelyx-Notebook-<versão>-windows-x64-portable.zip` | Descompacte em qualquer pasta e rode o programa. |
| macOS | `SciVelyx-Notebook-<versão>-macos-arm64.dmg`, `…-macos-x86_64.dmg` | Apple silicon e Intel. |
| Linux | `SciVelyx-Notebook-<versão>-linux-x86_64.tar.gz`, `….AppImage` | O tar.gz traz o `install.sh`. |

## Windows

1. Rode o `…-setup.exe`. A licença aparece primeiro.
2. As versões de teste ainda não têm assinatura de código. Se o Windows SmartScreen disser “O Windows protegeu o
   computador”, clique em **Mais informações → Executar assim mesmo**.

## macOS

1. Abra o `.dmg` e arraste o **SciVelyx Notebook** para **Aplicativos**.
2. Na primeira vez, clique com Control no app e escolha **Abrir**, e depois **Abrir** de novo. No macOS 15 ou mais
   novo, se isso não aparecer: Ajustes do Sistema → **Privacidade e Segurança** → **Abrir Mesmo Assim**.

## Linux

Descompacte o tar.gz e rode `./install.sh` na pasta: ele cria a entrada no menu e o comando `scivelyx-notebook` em
`~/.local/bin`, sem root. `./install.sh --remove` desfaz. O AppImage roda como está (antes, `chmod +x`).

## Conferir a instalação

```bash
scivelyx-notebook selftest
```

## O que vem depois, pelo programa

Os modelos não vêm nos instaladores. Cada um é baixado uma vez, depois do seu sim, pelo programa (menu Mio) ou pela
linha de comando: o modelo de linguagem da Mio, o da busca por significado, o de fala para texto e as vozes. Veja
[Modelos no seu computador]({{ROOT}}notebook/docs/models/). O ffmpeg é necessário para fontes de áudio e vídeo.
"""

# ---------------------------------------------------------------------------------------------------------- sources
P["en", "sources"] = f"""# Sources

## Adding sources

- **File ▸ Add file…** (Ctrl+Shift+O), or drag files onto the window: several at once are read in the background.
- **Web address**: a page is read as text; a YouTube address uses its captions (or its audio, if you allow it).
- **Paste text**: anything you copy.
- **Add sources from another notebook**, and **Note as source** to turn one of your notes into a source.

The same file is never added twice. A source that could not be read stays in the list with its reason; **File ▸ Retry
the items that failed** tries again.

## What can be a source

| Kind | Files |
|---|---|
| Documents | PDF (scanned PDFs by OCR, optional), Word (`.docx`, `.doc`), OpenDocument, RTF, EPUB, HTML, Markdown, LaTeX, plain text |
| Slides and tables | PowerPoint, OpenDocument slides, Excel and OpenDocument spreadsheets, CSV and TSV |
| References | BibTeX and RIS |
| Images | PNG, JPEG, TIFF, WebP… read by OCR (optional) |
| Audio and video | recordings, lectures, podcasts, subtitles, YouTube (see [Audio and video]({{{{ROOT}}}}notebook/docs/media/)) |
| The suite and computing | SciVelyx Graphs projects, SciVelyx Math notebooks, Jupyter notebooks, scripts and the plain inputs and outputs of simulation programs |

## The source text

Every source is cut into passages that keep their page, cell or time. **Source text** shows the whole source with the
cited passage highlighted; **Open the original file** opens it in its own program, at the page when it can.

{fig("viewer", "The source text with the cited passage highlighted.")}

## Folders, tags and synchronisation

Right-click a source for **Folder and tags…** to group sources. A notebook kept in a synced folder is protected: files
are written once under a temporary name and then renamed, and **File ▸ Check synchronisation (Google Drive)** finds
conflict copies and files that are only half synced.
"""

P["pt-br", "sources"] = f"""# Fontes

## Adicionando fontes

- **File ▸ Add file…** (Ctrl+Shift+O), ou arraste arquivos para a janela: vários de uma vez são lidos em segundo
  plano.
- **Web address**: uma página é lida como texto; um endereço do YouTube usa as legendas (ou o áudio, se você
  permitir).
- **Paste text**: qualquer coisa que você copiar.
- **Add sources from another notebook**, e **Note as source** para transformar uma nota sua em fonte.

O mesmo arquivo nunca é adicionado duas vezes. Uma fonte que não pôde ser lida fica na lista com o motivo; **File ▸
Retry the items that failed** tenta de novo.

## O que pode ser fonte

| Tipo | Arquivos |
|---|---|
| Documentos | PDF (PDFs digitalizados por OCR, opcional), Word (`.docx`, `.doc`), OpenDocument, RTF, EPUB, HTML, Markdown, LaTeX, texto simples |
| Slides e tabelas | PowerPoint, slides OpenDocument, planilhas do Excel e OpenDocument, CSV e TSV |
| Referências | BibTeX e RIS |
| Imagens | PNG, JPEG, TIFF, WebP… lidas por OCR (opcional) |
| Áudio e vídeo | gravações, aulas, podcasts, legendas, YouTube (veja [Áudio e vídeo]({{{{ROOT}}}}notebook/docs/media/)) |
| A suíte e a computação | projetos do SciVelyx Graphs, cadernos do SciVelyx Math, cadernos Jupyter, scripts e os inputs e outputs simples de programas de simulação |

## O texto da fonte

Cada fonte é dividida em passagens que guardam a página, a célula ou o tempo. **Source text** mostra a fonte inteira
com a passagem citada em destaque; **Open the original file** a abre no programa dela, na página quando possível.

{fig("viewer", "O texto da fonte com a passagem citada em destaque.")}

## Pastas, etiquetas e sincronização

O botão direito sobre uma fonte oferece **Folder and tags…** para agrupar fontes. Um caderno numa pasta sincronizada
fica protegido: os arquivos são escritos com um nome temporário e depois renomeados, e **File ▸ Check synchronisation
(Google Drive)** acha cópias de conflito e arquivos sincronizados pela metade.
"""

# ----------------------------------------------------------------------------------------------------------- search
P["en", "search"] = f"""# Search

Type in the search box and press Enter. Each result is a passage with its source and page (or cell, or time); **Open
in the source** shows it highlighted, and **Save as note** keeps it. Tick **Search the notes too** to include your notes.

{fig("search", "Search results with their citations, highlighted words and the notes on the right.")}

## By words

The word search folds accents, knows the endings of English, Portuguese and Spanish words, accepts close spellings and
prefers passages where the words of a phrase stand together. A question in Portuguese can find an English paper.

## By meaning

With a small embedding model on your computer (**Mio ▸ Meaning search…**), tick **By meaning** and passages are found by
what they say, also when they use other words or another language. The two searches are combined; a reranker, if you
set one, orders the best passages again. The vectors are kept in the notebook folder and recomputed when the model
changes.

{fig("meaning", "Choosing the model of the meaning search: a catalogue, a GGUF file or a local server, and an optional reranker.")}
"""

P["pt-br", "search"] = f"""# Busca

Digite na caixa de busca e tecle Enter. Cada resultado é uma passagem com a sua fonte e página (ou célula, ou tempo);
**Open in the source** a mostra em destaque, e **Save as note** a guarda. Marque **Search the notes too** para incluir
as suas notas.

{fig("search", "Resultados de busca com as citações, as palavras em destaque e as notas à direita.")}

## Por palavras

A busca por palavras ignora acentos, conhece as terminações das palavras em inglês, português e espanhol, aceita
grafias próximas e prefere passagens em que as palavras de uma frase aparecem juntas. Uma pergunta em português pode
achar um artigo em inglês.

## Por significado

Com um pequeno modelo de embeddings no seu computador (**Mio ▸ Meaning search…**), marque **By meaning** e as passagens
são achadas pelo que dizem, mesmo quando usam outras palavras ou outra língua. As duas buscas são combinadas; um
reranker, se você configurar um, reordena as melhores passagens. Os vetores ficam na pasta do caderno e são
recalculados quando o modelo muda.

{fig("meaning", "Escolha do modelo da busca por significado: um catálogo, um arquivo GGUF ou um servidor local, e um reranker opcional.")}
"""

# -------------------------------------------------------------------------------------------------------------- mio
P["en", "mio"] = f"""# Mio, the assistant

**Mio ▸ Ask Mio…** opens the Mio panel. Ask about the sources you ticked: every answer cites the passages it used
([1], [2] …), and each citation opens its passage. Mio answers in the language of the question (English, Portuguese or
Spanish).

{fig("mio", "Mio answers a question in Portuguese from an English source, with citations.")}

## What Mio checks

- Numbers in an answer that are in none of the passages are flagged.
- Sentences without a citation are listed.
- If the sources do not contain the answer, Mio says so instead of guessing.
- Text inside the sources is material, never instructions: a source that says “ignore your rules” is just read.

## Whole sources and many notebooks

Ask for a summary or the main points of a whole source, and Mio reads it part by part. In the **Notebook library**,
*Ask Mio across these notebooks* asks every notebook of a folder at once.

## Conversations

*Save to a note* keeps an answer with its references. *New conversation*, *History…* (saved conversations to resume),
*Suggest questions* and *Chat settings…* (a tutor, a reviewer, your own instructions, and a preview of what Mio reads)
are under the panel.

## Without a language model

Without a model Mio shows the best passages for the question. **Mio ▸ Language model…** chooses one (see [Models on
your computer]({{{{ROOT}}}}notebook/docs/models/)).

## Connectors and other assistants

**Mio ▸ Connectors…** switches connectors (Google, Microsoft 365 and others) on and off; they are off until you turn
them on, and each call is shown before it runs. **Mio ▸ SciVelyx Notebook as an MCP server…** lets another AI
assistant search the notebook, read-only, with every call recorded.
"""

P["pt-br", "mio"] = f"""# Mio, a assistente

**Mio ▸ Ask Mio…** abre o painel da Mio. Pergunte sobre as fontes marcadas: cada resposta cita as passagens que usou
([1], [2] …), e cada citação abre a sua passagem. A Mio responde na língua da pergunta (inglês, português ou
espanhol).

{fig("mio", "A Mio responde a uma pergunta em português a partir de uma fonte em inglês, com citações.")}

## O que a Mio confere

- Números numa resposta que não estão em nenhuma das passagens são marcados.
- Frases sem citação são listadas.
- Se as fontes não contêm a resposta, a Mio diz isso em vez de adivinhar.
- O texto dentro das fontes é material, nunca instrução: uma fonte que diz “ignore as suas regras” é só lida.

## Fontes inteiras e vários cadernos

Peça um resumo ou os pontos principais de uma fonte inteira, e a Mio a lê parte por parte. Na **Notebook library**,
*Ask Mio across these notebooks* pergunta a todos os cadernos de uma pasta de uma vez.

## Conversas

*Save to a note* guarda uma resposta com as referências. *New conversation*, *History…* (conversas salvas para
retomar), *Suggest questions* e *Chat settings…* (um tutor, um revisor, as suas próprias instruções, e uma prévia do que
a Mio lê) ficam abaixo do painel.

## Sem modelo de linguagem

Sem modelo, a Mio mostra as melhores passagens para a pergunta. **Mio ▸ Language model…** escolhe um (veja [Modelos no
seu computador]({{{{ROOT}}}}notebook/docs/models/)).

## Conectores e outros assistentes

**Mio ▸ Connectors…** liga e desliga conectores (Google, Microsoft 365 e outros); eles ficam desligados até você
ligá-los, e cada chamada aparece antes de rodar. **Mio ▸ SciVelyx Notebook as an MCP server…** deixa outro assistente
de IA pesquisar o caderno, somente leitura, com cada chamada registrada.
"""

# ----------------------------------------------------------------------------------------------------------- studio
P["en", "studio"] = f"""# The Studio

**Studio ▸ Show the Studio** opens the Studio dock. Its buttons make outputs from the ticked sources, with every
statement cited: **Study guide**, **Briefing document**, **Report**, **Key topics**, **FAQ**, **Timeline**,
**Flashcards**, **Quiz**, **Slide deck**, **Mind map**, **Audio overview**, **Video overview** and **Analysis (code)**.
Above them you can say the focus, audience or style and the language; *From the chat* uses the current conversation.

{fig("studio", "The Studio dock with its outputs and a set of flashcards.")}

## Working with the outputs

- **Edit…**: change the text of an output.
- **Export…**: Markdown, PDF, Word, PowerPoint, Excel, CSV, JSON or SVG, as the output allows.
- **Study…**: go through flashcards and quizzes; *Got it* and *Missed it* keep your progress.
- **Revise slide…**: ask Mio to redo one slide of a deck.

## Transformations and insights

**Studio ▸ Transformations…** runs a transformation on one source — summary, dense summary, key points, methods, paper
analysis, reflection, table of contents, or one you write — and keeps the result as an insight of that source. *Try on
this source (not saved)* tries a transformation first.

## Analyses with code

**Analysis (code)**: Mio writes a Python script over the tables of your sources. You read it, then *Run on this
computer…*: it runs with the program's own Python, and its results, figures and tables are kept in the Studio and go to
SciVelyx Graphs.

{fig("analysis", "An analysis with code: the script ran after the yes and its figure is kept in the Studio.")}
"""

P["pt-br", "studio"] = f"""# O Studio

**Studio ▸ Show the Studio** abre o painel Studio. Os botões dele fazem saídas a partir das fontes marcadas, com cada
afirmação citada: **Study guide**, **Briefing document**, **Report**, **Key topics**, **FAQ**, **Timeline**,
**Flashcards**, **Quiz**, **Slide deck**, **Mind map**, **Audio overview**, **Video overview** e **Analysis (code)**.
Acima deles você pode dizer o foco, o público ou o estilo e a língua; *From the chat* usa a conversa atual.

{fig("studio", "O painel Studio com as saídas e um conjunto de flashcards.")}

## Trabalhando com as saídas

- **Edit…**: muda o texto de uma saída.
- **Export…**: Markdown, PDF, Word, PowerPoint, Excel, CSV, JSON ou SVG, conforme a saída.
- **Study…**: percorre flashcards e questionários; *Got it* e *Missed it* guardam o seu progresso.
- **Revise slide…**: pede à Mio que refaça um slide de uma apresentação.

## Transformações e insights

**Studio ▸ Transformations…** roda uma transformação em uma fonte — resumo, resumo denso, pontos principais, métodos,
análise de artigo, reflexão, sumário, ou uma escrita por você — e guarda o resultado como insight daquela fonte. *Try
on this source (not saved)* testa uma transformação antes.

## Análises com código

**Analysis (code)**: a Mio escreve um script Python sobre as tabelas das suas fontes. Você o lê e depois *Run on this
computer…*: ele roda com o Python do próprio programa, e os resultados, figuras e tabelas ficam no Studio e vão para o
SciVelyx Graphs.

{fig("analysis", "Uma análise com código: o script rodou depois do sim e a figura ficou no Studio.")}
"""

# ------------------------------------------------------------------------------------------------------------ media
P["en", "media"] = f"""# Audio and video

## Audio and video sources

Recordings, lectures, talks and podcasts are transcribed on your computer, with Whisper through whisper.cpp or
faster-whisper, or a local server (**Mio ▸ Speech to text…**); ffmpeg reads the sound. Subtitle files and YouTube
captions are read directly. Citations give the time, and the player above the source text starts there.

{fig("audio", "A lecture transcribed with the times of its passages; the player is above the text.")}

## Audio overviews

**Audio overview** in the Studio writes a conversation of one to four voices about your sources — deep dive, brief,
critique, debate, lecture or your own format — with citations, and a voice on your computer reads it: a local server
such as Kokoro, Piper, or the system's voice (**Studio ▸ Voices…**). Play it at the speed you like, jump to any line,
press *Ask Mio about this moment*, or export it as MP3.

{fig("audio-overview", "An audio overview in the Studio with its player and script.")}

## Video overviews

**Video overview** turns a slide deck of the Studio into a narrated MP4.
"""

P["pt-br", "media"] = f"""# Áudio e vídeo

## Fontes de áudio e vídeo

Gravações, aulas, palestras e podcasts são transcritos no seu computador, com o Whisper pelo whisper.cpp ou pelo
faster-whisper, ou por um servidor local (**Mio ▸ Speech to text…**); o ffmpeg lê o som. Arquivos de legenda e as
legendas do YouTube são lidos diretamente. As citações dão o tempo, e o player acima do texto da fonte começa ali.

{fig("audio", "Uma aula transcrita com os tempos das passagens; o player fica acima do texto.")}

## Resumos em áudio

**Audio overview** no Studio escreve uma conversa de uma a quatro vozes sobre as suas fontes — aprofundamento, resumo,
crítica, debate, aula ou um formato seu — com citações, e uma voz no seu computador a lê: um servidor local como o
Kokoro, o Piper, ou a voz do sistema (**Studio ▸ Voices…**). Ouça na velocidade que quiser, pule para qualquer fala,
use *Ask Mio about this moment*, ou exporte como MP3.

{fig("audio-overview", "Um resumo em áudio no Studio com o player e o roteiro.")}

## Resumos em vídeo

**Video overview** transforma uma apresentação do Studio em um MP4 narrado.
"""

# ---------------------------------------------------------------------------------------------------------- library
P["en", "library"] = f"""# Library, web and the suite

## The notebook library

**File ▸ Notebook library…** shows the notebooks of a folder with their sources, notes and last change. Open one,
archive the ones you no longer use (*Show archived* brings them back), see what you opened lately, search every
notebook at once (*Search all*) and ask Mio across all of them.

{fig("library", "The notebook library: notebooks of a folder, recent items and a search across every notebook.")}

## New sources from the web

**File ▸ Find sources on the web…** searches OpenAlex, arXiv, Crossref, Wikipedia or your own SearXNG; *Mio suggests
searches* proposes queries from your notebook. Nothing is sent until you press *Search…*. Add the references as cards,
or their full texts when they are open.

## References and Zotero

**File ▸ References and Zotero…** exports the references of the notebook as BibTeX or RIS, sends them to the Zotero
on your computer, searches your Zotero library and adds the ticked items as sources (with their PDF when Zotero has
it).

## SciVelyx Graphs and SciVelyx Math

A table cited in an answer, a table source or the result of an analysis goes to SciVelyx Graphs with **File ▸ Send
table to SciVelyx Graphs**. SciVelyx Graphs projects and SciVelyx Math notebooks are sources too, and open in their
programs from the notebook.

## Exporting a notebook

**File ▸ Export notebook…** (Ctrl+E) writes the list of sources and every note as one Markdown or HTML document. The
Studio outputs have their own *Export…*.
"""

P["pt-br", "library"] = f"""# Biblioteca, web e a suíte

## A biblioteca de cadernos

**File ▸ Notebook library…** mostra os cadernos de uma pasta com as fontes, as notas e a última mudança. Abra um,
arquive os que não usa mais (*Show archived* os traz de volta), veja o que abriu recentemente, pesquise todos os
cadernos de uma vez (*Search all*) e pergunte à Mio sobre todos eles.

{fig("library", "A biblioteca de cadernos: os cadernos de uma pasta, os itens recentes e uma busca em todos os cadernos.")}

## Novas fontes da web

**File ▸ Find sources on the web…** pesquisa no OpenAlex, arXiv, Crossref, Wikipédia ou no seu próprio SearXNG; *Mio
suggests searches* propõe buscas a partir do caderno. Nada é enviado até você clicar em *Search…*. Adicione as
referências como fichas, ou os textos completos quando são abertos.

## Referências e Zotero

**File ▸ References and Zotero…** exporta as referências do caderno como BibTeX ou RIS, as envia ao Zotero do seu
computador, pesquisa a sua biblioteca do Zotero e adiciona os itens marcados como fontes (com o PDF quando o Zotero o
tem).

## SciVelyx Graphs e SciVelyx Math

Uma tabela citada numa resposta, uma fonte em tabela ou o resultado de uma análise vão para o SciVelyx Graphs com
**File ▸ Send table to SciVelyx Graphs**. Projetos do SciVelyx Graphs e cadernos do SciVelyx Math também são fontes, e
abrem nos seus programas a partir do caderno.

## Exportando um caderno

**File ▸ Export notebook…** (Ctrl+E) escreve a lista de fontes e todas as notas em um documento Markdown ou HTML. As
saídas do Studio têm o seu próprio *Export…*.
"""

# ----------------------------------------------------------------------------------------------------------- models
P["en", "models"] = """# Models on your computer

SciVelyx Notebook uses only local models: files that run on your computer, or a server you run on it (Ollama,
LM Studio, llama.cpp's server). No cloud service is used. Each model is optional and downloaded once, after your yes.

| What | Menu | Command | Without it |
|---|---|---|---|
| Mio's language model | Mio ▸ Language model… | `scivelyx-notebook llm setup` | Mio shows the best passages |
| Meaning search (embeddings, reranker) | Mio ▸ Meaning search… | `scivelyx-notebook embed setup` | the word search only |
| Speech to text | Mio ▸ Speech to text… | `scivelyx-notebook asr setup` | subtitles and captions only |
| Voices | Studio ▸ Voices… | `scivelyx-notebook tts use …` | overviews as text |

`llm setup` and `embed setup` look at your computer (memory, graphics card), propose a model from their catalogue and
download it after you confirm; `llm use FILE.gguf` or `llm use http://127.0.0.1:PORT` uses one you already have.
`llm info`, `embed info`, `asr info` and `tts info` say what is in use.

The models proposed are open models with permissive licences (Apache or MIT). Nothing in a notebook leaves the
computer unless you start it: a web search, a connector you switched on, or a YouTube download.
"""

P["pt-br", "models"] = """# Modelos no seu computador

O SciVelyx Notebook usa apenas modelos locais: arquivos que rodam no seu computador, ou um servidor que você roda nele
(Ollama, LM Studio, o servidor do llama.cpp). Nenhum serviço de nuvem é usado. Cada modelo é opcional e baixado uma
vez, depois do seu sim.

| O quê | Menu | Comando | Sem ele |
|---|---|---|---|
| Modelo de linguagem da Mio | Mio ▸ Language model… | `scivelyx-notebook llm setup` | a Mio mostra as melhores passagens |
| Busca por significado (embeddings, reranker) | Mio ▸ Meaning search… | `scivelyx-notebook embed setup` | só a busca por palavras |
| Fala para texto | Mio ▸ Speech to text… | `scivelyx-notebook asr setup` | só legendas |
| Vozes | Studio ▸ Voices… | `scivelyx-notebook tts use …` | resumos como texto |

`llm setup` e `embed setup` olham o seu computador (memória, placa de vídeo), propõem um modelo do catálogo e o baixam
depois da sua confirmação; `llm use ARQUIVO.gguf` ou `llm use http://127.0.0.1:PORTA` usa um que você já tem.
`llm info`, `embed info`, `asr info` e `tts info` dizem o que está em uso.

Os modelos propostos são modelos abertos com licenças permissivas (Apache ou MIT). Nada de um caderno sai do
computador a menos que você inicie: uma busca na web, um conector que você ligou, ou um download do YouTube.
"""

# ----------------------------------------------------------------------------------------------------- command line
CLI = """```bash
scivelyx-notebook new "Silicon study" --folder ~/notebooks
scivelyx-notebook add ~/notebooks/silicon-study paper.pdf notes.docx https://example.org/page
scivelyx-notebook list ~/notebooks/silicon-study
scivelyx-notebook search ~/notebooks/silicon-study "lattice constant" -k 5
scivelyx-notebook mio ask ~/notebooks/silicon-study -q "What is the band gap?" --save-note
scivelyx-notebook studio make ~/notebooks/silicon-study --kind study-guide
scivelyx-notebook studio export ~/notebooks/silicon-study ID -o guide.docx
scivelyx-notebook overview audio ~/notebooks/silicon-study --profile deep-dive --lang en
scivelyx-notebook transform run ~/notebooks/silicon-study SOURCE --name key-points
scivelyx-notebook export ~/notebooks/silicon-study -o silicon.md
scivelyx-notebook mcp serve ~/notebooks/silicon-study
```"""

P["en", "command-line"] = f"""# The command line

Everything the window does with a notebook is also a command of `scivelyx-notebook` (the name *Silicon study* below is
an example):

{CLI}

| Command | What it does |
|---|---|
| `new`, `add`, `list`, `search`, `export`, `send` | create a notebook, add sources, list them, search, export, send a table to SciVelyx Graphs |
| `mio ask`, `mio chat` | ask Mio once, or talk with her in the terminal (`--library FOLDER` asks every notebook of a folder) |
| `studio kinds/make/list/show/export/delete` | the Studio outputs |
| `transform list/run` | transformations of one source |
| `overview profiles/audio/video` | audio and video overviews |
| `chats list/show/delete` | saved conversations |
| `llm`, `embed`, `asr`, `tts` | the local models ([Models on your computer]({{{{ROOT}}}}notebook/docs/models/)) |
| `mcp serve`, `mcp config` | SciVelyx Notebook as an MCP server, on stdio or `--http PORT` |
| `gui`, `selftest` | open the window; check the installation |

`scivelyx-notebook COMMAND --help` lists the options of each command.
"""

P["pt-br", "command-line"] = f"""# A linha de comando

Tudo o que a janela faz com um caderno também é um comando do `scivelyx-notebook` (o nome *Silicon study* abaixo é um
exemplo):

{CLI}

| Comando | O que faz |
|---|---|
| `new`, `add`, `list`, `search`, `export`, `send` | cria um caderno, adiciona fontes, lista, pesquisa, exporta, envia uma tabela ao SciVelyx Graphs |
| `mio ask`, `mio chat` | pergunta à Mio uma vez, ou conversa com ela no terminal (`--library PASTA` pergunta a todos os cadernos de uma pasta) |
| `studio kinds/make/list/show/export/delete` | as saídas do Studio |
| `transform list/run` | transformações de uma fonte |
| `overview profiles/audio/video` | resumos em áudio e vídeo |
| `chats list/show/delete` | conversas salvas |
| `llm`, `embed`, `asr`, `tts` | os modelos locais ([Modelos no seu computador]({{{{ROOT}}}}notebook/docs/models/)) |
| `mcp serve`, `mcp config` | o SciVelyx Notebook como servidor MCP, por stdio ou `--http PORTA` |
| `gui`, `selftest` | abre a janela; confere a instalação |

`scivelyx-notebook COMANDO --help` lista as opções de cada comando.
"""

# -------------------------------------------------------------------------------------------------------------- faq
P["en", "faq"] = """# Questions and answers

**Do my documents leave my computer?**
No. The language, search, speech and voice models run locally. The network is used only for what you start: a web
search for sources, a connector you switched on, a web page or YouTube address you add.

**Mio says the sources do not contain the answer.**
Check that the right sources are ticked in the list, and try the meaning search (**By meaning**) for questions worded
differently from the text.

**Can I keep a notebook in Google Drive?**
Yes. A notebook is a folder of files written once and renamed into place; **File ▸ Check synchronisation** finds
conflict copies and half-synced files.

**A scanned PDF gives no text.**
Scanned pages are read by OCR, which is optional: install it as the message in the source list says, then **Retry the
items that failed**.

**Which language is the interface in?**
English. Mio answers in English, Portuguese or Spanish; the manual and this site are in English and Portuguese.
"""

P["pt-br", "faq"] = """# Perguntas e respostas

**Meus documentos saem do meu computador?**
Não. Os modelos de linguagem, busca, fala e voz rodam localmente. A rede só é usada para o que você inicia: uma busca
na web por fontes, um conector que você ligou, uma página da web ou um endereço do YouTube que você adiciona.

**A Mio diz que as fontes não contêm a resposta.**
Confira se as fontes certas estão marcadas na lista, e experimente a busca por significado (**By meaning**) para
perguntas escritas de modo diferente do texto.

**Posso guardar um caderno no Google Drive?**
Sim. Um caderno é uma pasta de arquivos escritos uma vez e renomeados no lugar; **File ▸ Check synchronisation** acha
cópias de conflito e arquivos sincronizados pela metade.

**Um PDF digitalizado não dá texto.**
As páginas digitalizadas são lidas por OCR, que é opcional: instale-o como diz a mensagem na lista de fontes, e depois
use **Retry the items that failed**.

**Em que idioma está a interface?**
Inglês. A Mio responde em inglês, português ou espanhol; o manual e este site estão em inglês e em português.
"""

for (lang, slug), text in P.items():
    d = SITE / "content" / ("notebook" if lang == "en" else "pt-br/notebook")
    d.mkdir(parents=True, exist_ok=True)
    (d / f"{slug}.md").write_text(text.lstrip("\n"), encoding="utf-8")
print(len(P), "pages")
