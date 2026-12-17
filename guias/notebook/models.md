# Models on your computer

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
