# Mio, a assistente

A Mio é a assistente da SciVelyx Suite. Mio ▸ Ask Mio… (Ctrl+Alt+M) abre o painel dela ao lado da estrutura. Ela
responde em português, inglês ou espanhol; nada muda e nada sai do computador sem o seu sim.

## O que a Mio responde

A Mio responde com as ferramentas do próprio programa, nunca com a memória do modelo de linguagem:

- **o que está aberto**: o tipo de cada arquivo e o que o atual contém;
- **a energia**: final, livre e por átomo, a entalpia, o nível de Fermi e a variação ao longo dos passos;
- **a convergência**: se o cálculo terminou, se o SCF convergiu e se a relaxação atingiu o critério, a maior força e
  a pressão, com o que olhar quando algo não convergiu;
- **a estrutura**: fórmula, átomos, célula, volume, densidade e grupo espacial (spglib);
- **o gap**: direto ou indireto, as bordas das bandas e os seus pontos k, ou que é um metal;
- **a DOS**: o valor no nível de Fermi, as projeções do arquivo e, de uma projeção ("Fe:d", "os estados p do O"), o
  valor no nível de Fermi e os elétrons;
- **as cargas** e os momentos magnéticos por átomo e por elemento;
- **os problemas de um input**, achados pelo verificador do programa.

Diga o nome de um arquivo no pedido ("o gap de si_bands", "a energia do cálculo do QE") quando houver vários abertos.

![A Mio responde se uma relaxação do SIESTA convergiu, a partir do leitor do próprio programa.]({{AROOT}}assets/dft/mio-convergence.webp)

## Inputs que a Mio prepara

"Crie um input de relax do SIESTA com MeshCutoff 300", "crie um input do VASP para bandas, spin polarizado", "um
vc-relax do QE desta estrutura com malha 6x6x6 e ecutwfc 50": a Mio lê o código, a tarefa, a malha de pontos k e os
campos do formulário do código, monta o input com o modelo do programa para a estrutura da aba atual, verifica com o
verificador do programa e mostra. Nada é gravado até você apertar **Write the input**; os arquivos vão para a pasta
do arquivo da estrutura, nunca por cima de um arquivo existente, e abrem em abas. Sem malha no pedido, a Mio usa uma
de espaçamento k de 0,03 Å⁻¹ (um ponto k ao longo de um vácuo).

![Um input proposto pela Mio, conferido pelo programa e escrito só depois do sim.]({{AROOT}}assets/dft/mio-input-proposal.webp)

## Scripts, habilidades e conectores

- Um pedido com a palavra "script" faz a Mio escrever um script Python a partir das receitas testadas: as energias
  de cada output de uma pasta, os passos de um cálculo, o gap, uma DOS projetada, uma conversão, uma supercélula,
  inputs de convergência de pontos k ou de corte, a verificação de cada input de uma pasta. Ele abre no painel
  Python; quem roda é você.
- Habilidades são receitas de vários passos chamadas por uma frase ou por /nome: /run-report (convergência,
  energia, estrutura e cargas), /electronic-summary (gap e DOS), /relax-next (a convergência e um input de
  relaxação). As suas próprias habilidades são arquivos JSON em Mio ▸ Skills folder.
- Os conectores (Mio ▸ Connectors…) alcançam serviços de fora — Crossref, Zotero, GitHub, pacotes de escritório,
  agendas — e ficam desligados até você ligá-los; cada chamada é mostrada por inteiro e só roda quando você
  confirma.

## O modelo de linguagem

Com um modelo de linguagem a Mio conversa naturalmente e cita o manual; sem ele, responde com as suas regras. O
modelo roda no seu computador (Mio ▸ Language model…, ou `scivelyx-dft llm setup`, que recomenda um para a sua
memória e placa de vídeo; `scivelyx-dft llm use ARQUIVO.gguf` ou um servidor local como o Ollama). Cada número da
resposta do modelo é procurado no que as ferramentas lhe deram; os números não achados aparecem como não verificados.

## O SciVelyx DFT como servidor MCP

Outro assistente (Claude Desktop, uma IDE) pode usar o SciVelyx DFT pelo Model Context Protocol:
`scivelyx-dft mcp serve ARQUIVOS…` (Mio ▸ SciVelyx DFT as an MCP server… dá a entrada para copiar nas configurações
dele). Ele oferece open, info, ask, summary, check_input, propose_input, fields, guide, write_script e api; run_script
só com `--allow-scripts`. Os inputs que ele propõe são devolvidos, nunca gravados.

## No terminal

`scivelyx-dft mio ask ARQUIVOS -q "convergiu?"`, `scivelyx-dft mio ask ARQUIVO -q "crie um input de relax do QE"
--apply -o pasta` (grava o input), `scivelyx-dft mio chat ARQUIVOS`, `scivelyx-dft mio skills`.
