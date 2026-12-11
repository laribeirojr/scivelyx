# SciVelyx DFT

O SciVelyx DFT prepara, roda e analisa cálculos de teoria do funcional da densidade de sete códigos: SIESTA, Quantum
ESPRESSO (pw.x e os outros programas), VASP, CASTEP, FHI-aims, CP2K e ABACUS. Faz parte da SciVelyx Suite: os
resultados vão para o SciVelyx Graphs para as figuras, e as trajetórias para o SciVelyx MD.

## Instalação

Veja [Instalação]({{ROOT}}dft/docs/install/): os instaladores trazem o Python e todas as bibliotecas, os códigos de DFT são instalados por você, e Run ▸ Programs of the codes os encontra.

## A janela

- **Calculations** (à esquerda): as pastas abertas (File ▸ Open folder…, Ctrl+Shift+O) com todos os arquivos que o
  SciVelyx DFT lê; um duplo clique abre o arquivo numa aba.
- **As abas** (no centro): um input abre no seu editor, com os problemas achados enquanto você digita; um output abre
  com os passos, energias, forças e cargas; bandas, DOS, grades, fônons e outros resultados abrem nas suas vistas.
- **Structure** (à direita): a estrutura da aba atual em 3D (View ▸ Style, Colours, Bonds, Polyhedra; forças e
  momentos magnéticos como setas).
- **Runs** (embaixo): os cálculos iniciados pela janela, com o progresso.
- **Python** (View ▸ Python console and scripts, Ctrl+Shift+P) e **Mio** (Mio ▸ Ask Mio…, Ctrl+Alt+M), a
  assistente.

![Uma dinâmica molecular do VASP: cada passo em uma tabela, energias, temperatura e convergência do SCF em gráficos, a célula no painel Structure.]({{AROOT}}assets/dft/vasp-md.webp)

## Abrir arquivos

File ▸ Open file… (Ctrl+O) abre qualquer arquivo que o SciVelyx DFT lê: inputs (fdf, input do pw.x,
INCAR/POSCAR/KPOINTS, .cell e .param, control.in e geometry.in, .inp do CP2K, INPUT/STRU/KPT do ABACUS), outputs dos
sete códigos, arquivos de bandas e de DOS, grades volumétricas (cube, XSF, CHGCAR, grades binárias do SIESTA …),
fônons e arquivos de estrutura (CIF, XSF, XYZ, PDB). No terminal, `scivelyx-dft info ARQUIVO` diz o que é um arquivo
e o que ele contém.

## Menus

- **File**: New input (Ctrl+N), Open file, Open folder, Save, Save as, Close tab, temas.
- **Calculation**: Check the input (F7), converter a estrutura para outro código, Show the band structure (Ctrl+B),
  Band path and Brillouin zone (Ctrl+K), exportar como gnubands ou bands.x, enviar os resultados ao SciVelyx Graphs
  (Ctrl+G), enviar a trajetória ao SciVelyx MD (Ctrl+M).
- **Build**: Edit the structure (Ctrl+E), supercélulas, slabs, vácuo, nanotubos, grafeno, Save the structure as.
- **Analysis**: Symmetry, Coordination polyhedra, Bonds, Measure the selected atoms, Morphology, supercélulas
  deslocadas para fônons.
- **Run**: Run the current input (F5), com processos e threads (Shift+F5), Submit to a queue or another computer
  (Ctrl+F5), Stop, Continue (restart), scripts de fila, inputs de pós-processamento do pw.x, JobList do SIESTA, os
  programas dos códigos, Run a Python script.
- **View**, **Mio** e **Help**.
