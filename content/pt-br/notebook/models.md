# Modelos no seu computador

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
