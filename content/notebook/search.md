# Search

Type in the search box and press Enter. Each result is a passage with its source and page (or cell, or time); **Open
in the source** shows it highlighted, and **Save as note** keeps it. Tick **Search the notes too** to include your notes.

![Search results with their citations, highlighted words and the notes on the right.]({{AROOT}}assets/notebook/search.webp)

## By words

The word search folds accents, knows the endings of English, Portuguese and Spanish words, accepts close spellings and
prefers passages where the words of a phrase stand together. A question in Portuguese can find an English paper.

## By meaning

With a small embedding model on your computer (**Mio ▸ Meaning search…**), tick **By meaning** and passages are found by
what they say, also when they use other words or another language. The two searches are combined; a reranker, if you
set one, orders the best passages again. The vectors are kept in the notebook folder and recomputed when the model
changes.

![Choosing the model of the meaning search: a catalogue, a GGUF file or a local server, and an optional reranker.]({{AROOT}}assets/notebook/meaning.webp)
