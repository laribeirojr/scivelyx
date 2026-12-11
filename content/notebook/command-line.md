# The command line

Everything the window does with a notebook is also a command of `scivelyx-notebook` (the name *Silicon study* below is
an example):

```bash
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
```

| Command | What it does |
|---|---|
| `new`, `add`, `list`, `search`, `export`, `send` | create a notebook, add sources, list them, search, export, send a table to SciVelyx Graphs |
| `mio ask`, `mio chat` | ask Mio once, or talk with her in the terminal (`--library FOLDER` asks every notebook of a folder) |
| `studio kinds/make/list/show/export/delete` | the Studio outputs |
| `transform list/run` | transformations of one source |
| `overview profiles/audio/video` | audio and video overviews |
| `chats list/show/delete` | saved conversations |
| `llm`, `embed`, `asr`, `tts` | the local models ([Models on your computer]({{ROOT}}notebook/docs/models/)) |
| `mcp serve`, `mcp config` | SciVelyx Notebook as an MCP server, on stdio or `--http PORT` |
| `gui`, `selftest` | open the window; check the installation |

`scivelyx-notebook COMMAND --help` lists the options of each command.
