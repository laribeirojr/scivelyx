# A linha de comando

Tudo o que a janela faz com um caderno também é um comando do `scivelyx-notebook` (o nome *Silicon study* abaixo é um
exemplo):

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

| Comando | O que faz |
|---|---|
| `new`, `add`, `list`, `search`, `export`, `send` | cria um caderno, adiciona fontes, lista, pesquisa, exporta, envia uma tabela ao SciVelyx Graphs |
| `mio ask`, `mio chat` | pergunta à Mio uma vez, ou conversa com ela no terminal (`--library PASTA` pergunta a todos os cadernos de uma pasta) |
| `studio kinds/make/list/show/export/delete` | as saídas do Studio |
| `transform list/run` | transformações de uma fonte |
| `overview profiles/audio/video` | resumos em áudio e vídeo |
| `chats list/show/delete` | conversas salvas |
| `llm`, `embed`, `asr`, `tts` | os modelos locais ([Modelos no seu computador]({{ROOT}}notebook/docs/models/)) |
| `mcp serve`, `mcp config` | o SciVelyx Notebook como servidor MCP, por stdio ou `--http PORTA` |
| `gui`, `selftest` | abre a janela; confere a instalação |

`scivelyx-notebook COMANDO --help` lista as opções de cada comando.
