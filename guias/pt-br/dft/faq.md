# Perguntas e respostas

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
