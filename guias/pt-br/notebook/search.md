# Busca

Digite na caixa de busca e tecle Enter. Cada resultado é uma passagem com a sua fonte e página (ou célula, ou tempo);
**Open in the source** a mostra em destaque, e **Save as note** a guarda. Marque **Search the notes too** para incluir
as suas notas.

![Resultados de busca com as citações, as palavras em destaque e as notas à direita.]({{AROOT}}assets/notebook/search.webp)

## Por palavras

A busca por palavras ignora acentos, conhece as terminações das palavras em inglês, português e espanhol, aceita
grafias próximas e prefere passagens em que as palavras de uma frase aparecem juntas. Uma pergunta em português pode
achar um artigo em inglês.

## Por significado

Com um pequeno modelo de embeddings no seu computador (**Mio ▸ Meaning search…**), marque **By meaning** e as passagens
são achadas pelo que dizem, mesmo quando usam outras palavras ou outra língua. As duas buscas são combinadas; um
reranker, se você configurar um, reordena as melhores passagens. Os vetores ficam na pasta do caderno e são
recalculados quando o modelo muda.

![Escolha do modelo da busca por significado: um catálogo, um arquivo GGUF ou um servidor local, e um reranker opcional.]({{AROOT}}assets/notebook/meaning.webp)
