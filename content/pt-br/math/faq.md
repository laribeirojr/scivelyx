# Perguntas e respostas

**Preciso do Mathematica, do Octave ou do Scilab?**
Não. O SciVelyx Math é Python (SymPy, mpmath, NumPy, SciPy) e calcula sozinho; as funções dos três programas estão lá
com os seus próprios nomes. O Octave e o Scilab só são usados nas células `%%octave` e `%%scilab` e para rodar arquivos
`.m` e `.sce`, se você os tiver instalados.

**Ele roda a linguagem Wolfram?**
Não toda. As funções do Mathematica são oferecidas com os seus nomes sobre o SymPy, e uma célula pode ser escrita na
sintaxe do Mathematica depois de `%%mathematica`, lida pelo analisador do próprio programa. A Mio pode dizer se uma
função existe e quão completa ela é.

**Posso abrir meus cadernos Jupyter?**
Sim: arquivos `.ipynb` abrem como cadernos, e os cadernos podem ser salvos como `.ipynb`. Os cadernos são exportados
para HTML, PDF e LaTeX.

**Por que uma célula dá uma forma diferente da do Mathematica?**
O motor simbólico é o SymPy, que pode escrever um resultado equivalente de outra forma. `simplify`,
`mma.FullSimplify` ou `N(…)` costumam levá-lo à forma esperada; os números podem ser pedidos em qualquer precisão.

**Uma célula não termina nunca.**
**Kernel ▸ Interrupt** (ou o botão da barra de ferramentas) a interrompe; as variáveis das células anteriores ficam.
**Restart** inicia um kernel limpo.

**A Mio pode enviar meus cadernos para algum lugar?**
Não. O modelo de linguagem da Mio roda no seu computador; os conectores ficam desligados até você ligá-los.
