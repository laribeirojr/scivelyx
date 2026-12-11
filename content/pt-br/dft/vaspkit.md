# Tarefas do VASPKIT

As tarefas de pré- e pós-processamento do VASPKIT para o VASP, pelos seus números.

Analysis ▸ VASPKIT tasks roda as versões do próprio SciVelyx DFT das tarefas do VASPKIT no arquivo atual ou na sua
pasta; as respostas que o VASPKIT pede são digitadas como campos `nome = valor`, e os arquivos vão para
`vaspkit_<tarefa>` ao lado do arquivo. As mesmas tarefas estão no terminal
(`scivelyx-dft vaspkit TAREFA CAMINHO nome=valor …`), nos scripts (`vaspkit(tarefa, caminho, folder=…)`) e na Mio
("rode o VASPKIT 302 aqui"). Cada uma foi conferida com o VASPKIT 1.5.1 nos mesmos arquivos.

- **Cortes, caminhos, supercélulas de uma grade e STM** (310, 318, 320, 325, 420, 425, 430): a densidade de carga ou
  o potencial num plano (hkl) que passa por um átomo, ao longo de um caminho, na malha de uma supercélula, e imagens
  de STM de altura constante ou de corrente constante de um PARCHG. O VASPKIT mostra o plano 1,5 passo da malha
  acima do átomo; `through_atom=1` dá o plano que passa por ele.
- **Caminhos k** (301–305): caminhos 1D (Γ–Z), 2D (quadrado, retangular, hexagonal, oblíquo) e de volume (Hinuma
  et al.), e os arquivos do caminho para o Wannier90 e o phonopy.
- **Inputs** (101, 108): os presets de INCAR do VASPKIT ("STH6D3" é estática + HSE06 + D3) e sua verificação de uma
  pasta do VASP.
- **Estruturas** (601/608, 800, 802): o resumo de simetria, todas as supercélulas ortogonais até um número de átomos,
  e ligas substitucionais aleatórias.
- **Outras** (725, 927): um PCDAT como PCF.dat; as bordas de banda de uma camada 2D em relação ao nível de vácuo.

![Uma tarefa do VASPKIT e as respostas dela: os arquivos vão para a pasta do input.]({{AROOT}}assets/dft/vaspkit-dialog.webp)
