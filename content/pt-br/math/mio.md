# Mio, a assistente

A Mio é a assistente da SciVelyx Suite. Mio ▸ Ask Mio… (Ctrl+Alt+M) abre o painel dela ao lado do caderno. Ela
responde em português, inglês ou espanhol; nada é adicionado ao caderno e nada sai do computador sem o seu sim.

## Calculando uma célula

Peça com palavras simples: "integre x^2 sin(x) de 0 a pi", "derivada segunda de x^3 ln x", "resolva x^2 - 5x + 6 =
0", "limite de sin(x)/x quando x tende a 0", "série de Taylor de cos(x) em torno de pi até ordem 4", "resolva y'' +
y = 0 com y(0)=1, y'(0)=0", "autovalores de [[2, 1], [1, 2]]", "soma de 1/k^2 para k de 1 a oo", "valor numérico de
sqrt(2) com 30 dígitos", "transformada de Laplace de t^2 e^(-t)", "gráfico de x^2 em [-2, 2]". Escreva a matemática
como numa calculadora: `x^2`, `2x`, `sen x`, `ln x`, `e^x`, `sqrt(…)`, `pi`, `oo`.

A Mio escreve a célula que você escreveria, calcula num kernel dela (nunca no do caderno) e confere o resultado por
um segundo caminho: uma primitiva é derivada de volta, uma integral definida é comparada com uma quadratura
numérica, as soluções são substituídas na equação, um limite é comparado com uma extrapolação numérica, uma série
com os coeficientes de Taylor, a solução de uma EDO com `checkodesol`. Ela mostra o resultado, a célula e a
conferência. Aperte **Add the cell** para colocá-la abaixo da célula selecionada e rodá-la.

![A Mio transforma uma conta em palavras em uma célula, conferida por um segundo caminho.]({{AROOT}}assets/math/mio-cell.webp)

## O caderno

- "o que tem neste caderno?": as células, quantas rodaram e falharam, os gráficos, a célula selecionada;
- "por que minha célula falhou?": cada célula que falhou com a linha e a mensagem, e o que costuma causar o erro
  aqui (um nome não definido, `^` para potência, sintaxe do Mathematica sem `%%mathematica`, uma função numérica
  num símbolo …);
- "quais variáveis estão definidas?": as variáveis do kernel do caderno.

![A Mio explica os erros das células do caderno.]({{AROOT}}assets/math/mio-errors.webp)

## Outros programas

- "o Octave tem ode45?", "scilab.ui_observer está coberta?", "o que é FoxH no SciVelyx Math?": o nome da função
  aqui, quão completa ela é e como foi conferida, das listas de cobertura, com a documentação dela.
- "traduza este código Mathematica: Integrate[x^2, {x, 0, 1}]": uma célula `%%mathematica`, calculada aqui. Código
  do Octave e do Scilab vira uma célula `%%octave` ou `%%scilab` para o seu próprio programa, com as funções que o
  SciVelyx Math tem com os mesmos nomes.
- Com um diagrama Xcos aberto: os blocos, as ligações e o tempo final, e uma célula que o simula.

## Scripts, habilidades e conectores

"escreva um script que tabele uma função", "um script para rodar o caderno com vários parâmetros": a Mio escreve um
script a partir de receitas testadas; ele abre no editor do console e só roda quando você o roda. Habilidades são
receitas de vários passos, chamadas por uma frase ou por `/nome` (`/notebook-check`, `/taylor-and-plot cos(x)`,
`/function-report ode45`); as suas habilidades vão em `~/.scivelyx-math/mio/skills`. Os conectores (Mio ▸
Connectors) enviam resultados para serviços externos só depois que você confirma cada chamada; vêm desligados.

## O modelo de linguagem

A Mio funciona sem modelo de linguagem: as regras dela escolhem a ferramenta e os trechos do manual respondem às
perguntas sobre o programa. Com um modelo (Mio ▸ Language model…), ela também conversa: responde a partir dos
trechos e dos resultados das ferramentas, cita os trechos, e cada número da resposta é conferido com o que as
ferramentas deram. O modelo roda só no seu computador: um arquivo GGUF rodado pelo llama.cpp, ou um servidor neste
computador.

## Para outros assistentes

`scivelyx-math mcp serve notas.svmath` faz do SciVelyx Math um servidor MCP: outro assistente (Claude Desktop, uma
IDE) pode ler o caderno, pedir células conferidas e buscar neste manual. `scivelyx-math mio ask notas.svmath -q "…"`
pergunta à Mio pelo terminal.
