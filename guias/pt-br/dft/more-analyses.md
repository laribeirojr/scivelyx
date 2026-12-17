# Mais análises

Os gráficos do PyProcar, os plugins do app do AiiDAlab, as análises do Materials Studio e do QuantumATK, e os programas de pós-processamento do Quantum ESPRESSO e do ABACUS.

## Gráficos do PyProcar

Análise ▸ PyProcar desenha o que o PyProcar desenha a partir de um PROCAR do VASP:

- **Bandas** em cinco modos: simples, paramétrico (colorido pelo peso dos átomos e orbitais que você indicar),
  dispersão, atômico (os níveis de um átomo ou molécula isolada) e sobreposto (s, p e d como faixas coloridas);
  coloridas por S_x, S_y ou S_z numa execução com spin–órbita, ou pela assimetria de spin (up − down)/(up + down).
- **DOS** do vasprun.xml, empilhada por espécie ou orbital, ou colorida por uma projeção; **bandas com a DOS** lado a
  lado; as bandas de **várias execuções** num só gráfico.
- **Desdobramento**: as bandas de uma supercélula (um PROCAR com fases, LORBIT = 12) com o peso de cada estado na
  célula primitiva.
- **Fermi 2D**: os contornos de energia constante de uma execução numa malha k 2D (gere a malha com `scivelyx-dft
  pyprocar kmesh2d`) com a textura de spin como setas, e as superfícies E(k_x, k_y).
- **Superfície de Fermi projetada**: a superfície de Fermi colorida pelo peso de um átomo ou orbital, ou por uma
  componente do spin.

Uma aba de superfície de Fermi (BXSF ou FRMSF) também tem um controle de energia, um corte com sua área, uma caixa e as
áreas extremas de de Haas–van Alphen. As ferramentas de arquivo do PyProcar estão no terminal: `scivelyx-dft pyprocar
repair|cat|filter|kmesh2d`.

![Bandas paramétricas no estilo do PyProcar, coloridas pelo peso das projeções.]({{AROOT}}assets/dft/pyprocar-parametric-bands.webp)

## Bandas e PDOS numa só vista

**Análise ▸ Bandas e PDOS** desenha uma estrutura de bandas (ou bandas gordas de uma projeção) ao lado da DOS e da
PDOS agrupada por tipo ou por átomo e por orbital, num só eixo de energia relativo ao nível de Fermi, como
a vista de estrutura eletrônica do app AiiDAlab QE.

## Os plugins do app AiiDAlab

**Cálculo ▸ Plugins do AiiDAlab** grava, a partir da entrada do pw.x aberta na aba, as entradas de quatro fluxos do
app AiiDAlab QE, cada um na sua pasta com um script que o executa:

- **Cadeia do Wannier90**: scf, nscf na malha completa, as entradas do Wannier90 e do pw2wannier90, com as suas
  projeções (por exemplo `Si: sp3`) ou SCDM, uma janela congelada e um caminho de bandas.
- **Raman por deslocamentos finitos**: uma pasta por estrutura deslocada, com as entradas do pw.x e do ph.x para ε∞.
- **Níveis de caroço por XPS (ΔSCF)**: o estado fundamental e um cálculo por átomo inequivalente de um elemento, com
  um pseudopotencial de buraco de caroço (buraco inteiro, meio buraco ou XCH).
- **Sítios de parada do múon**: sítios candidatos na célula e uma relaxação de μ⁺ (ou múon) por sítio.

**Análise ▸ Plugins do AiiDAlab** lê os cálculos terminados: os modos Raman, as atividades e o espectro (com a matriz
dinâmica do ph.x em Γ), as energias de ligação de XPS, os deslocamentos e o espectro, os sítios distintos do múon
ordenados pela energia, e os centros e espalhamentos das funções de Wannier.

## Análises do CASTEP do Materials Studio

**Análise ▸ Materials Studio** trabalha sobre os arquivos do CASTEP como a análise do CASTEP do Materials
Studio:

- **Espectros de nível de caroço**: escolha o `.bands` de um cálculo de ELNES; o `.elnes_bin` (ou `_fmt`) e o
  `-out.cell` ao lado dele são usados. Cada borda (K1, L1, L2,3 … de cada espécie) é desenhada como o OptaDOS a
  calcula, com o alargamento de tempo de vida e de instrumento quando você pede.
- **Propriedades ópticas**: a partir do `.bands` e do `.ome_bin` de um cálculo óptico — a função dielétrica, o
  índice de refração, a absorção, a refletividade, a condutividade e a função de perda, para um pó (policristalino),
  uma polarização, luz não polarizada ou o tensor completo.
- **Superfície de Fermi de um cálculo do CASTEP**: um `.bands` (ou `.check`) numa malha de Monkhorst–Pack é
  desdobrado na grade completa, gravado como arquivo BXSF ao lado dele e aberto na vista de superfícies de Fermi.
- **Perfil de STM**: a densidade de Tersoff–Hamann dos estados entre o nível de Fermi e a tensão, a partir das
  funções de onda de um `.check`, e a sua imagem de corrente constante.

Os arquivos `.outmol` do DMol3 abrem com Arquivo ▸ Abrir; Análise ▸ GDIS ▸ Estruturas e energias de uma saída lista
as suas geometrias e energias.

## Análises de bandas do QuantumATK

**Análise ▸ QuantumATK** traz as análises de estrutura de bandas do QuantumATK para os resultados dos
códigos:

- **DOS por tetraedros de um cálculo**: um cálculo numa malha completa de pontos k (o `data-file-schema.xml` do QE, o
  `vasprun.xml` do VASP, um `.bands` do CASTEP, uma pasta do SIESTA ou um arquivo BXSF). As bandas são desdobradas na
  grade completa e a densidade de estados é calculada com tetraedros lineares, como o dos.x do QE faz; a DOS
  integrada é desenhada junto.
- **Estrutura de bandas efetiva (supercélula do QE)**: escolha o `data-file-schema.xml` de um cálculo de bandas do
  pw.x numa supercélula. Cada estado recebe o seu peso no vetor de onda da célula primitiva; os pontos grandes são os
  estados que pertencem à estrutura de bandas primitiva.
- **Estrutura de bandas complexa de um eletrodo**: um `.TSHS` ou `.HSX` do SIESTA de um eletrodo periódico. A parte
  real de k é desenhada para os estados que se propagam, a parte imaginária para os que decaem no gap.
- **Estrutura de bandas de superfície de um eletrodo**: a função espectral da camada da superfície do eletrodo
  semi-infinito ao longo de um caminho de pontos k transversais; estados de superfície aparecem como linhas fora das
  bandas do volume.
- **Autocanais de transmissão**: o `.TBT.nc` de um cálculo de dois eletrodos do TBtrans; os canais do eletrodo da
  esquerda para o da direita e as suas transmissões nas energias que você der.
- **Razões de participação inversas**: dos autoestados de um Hamiltoniano do SIESTA, por orbital e por átomo (perto
  de 1 para um estado localizado, pequenas para um deslocalizado).
- **Densidade de todos os elétrons (PAW)**: AECCAR0 + AECCAR2 do VASP, ou um cálculo PAW do QE (o pp.x roda com
  `plot_num = 21`).
- **Estrutura de bandas local de um dispositivo**, **Transporte de fônons (PHtrans)**, **Constantes de troca de
  configurações de spin**, **Luminescência de defeitos**, **Termos de solvatação de um cálculo** e **Momentos
  orbitais (VASP)**: a DOS do dispositivo ao longo do eixo de transporte; a transmissão de fônons e a
  condutância térmica de um cálculo do PHtrans; J das energias de cálculos em ordens de spin colineares diferentes
  (os sinais dos seus momentos); o modelo de coordenada configuracional a partir de duas geometrias e quatro
  energias; os termos de solvatação do VASPsol ou do QE-Environ; os momentos orbitais do VASP. Os potenciais de
  deformação de uma série de deformações estão nos scripts e na linha de comando (`scivelyx-dft qatk deformation`).
- **Acoplamento elétron–fônon (EPW)** e **Blindagem de RMN e EFG (QE-GIPAW)**: uma saída do epw.x mostra
  as autoenergias eletrônicas (ou o λ por modo e os resultados de Eliashberg); uma saída do gipaw.x mostra a
  blindagem isotrópica de cada átomo com as suas contribuições, ou os acoplamentos quadrupolares Cq e as
  assimetrias η.

![Uma densidade de estados pelo método do tetraedro, com o número de estados integrado.]({{AROOT}}assets/dft/qatk-tetra-dos.webp)

## Programas de pós-processamento do Quantum ESPRESSO

O comando `scivelyx-dft qe-post PROGRAMA SAVE` calcula o que esses programas do QE calculam, a partir da pasta
`prefix.save` de um cálculo do pw.x (os pseudopotenciais são procurados na pasta e depois em `--pseudo-dir`):

- `paw-ae`: a densidade de todos os elétrons do PAW, com o caroço (`plot_num = 21` do pp.x) ou sem ele
  (`--valence`, `plot_num = 17`), em arquivo cube.
- `epsilon`: a função dielétrica, a absorção, o EELS e ε(iω) do epsilon.x (quatro arquivos); `--nonlocal`
  acrescenta o termo do pseudopotencial não local que o epsilon.x inclui (arquivos de norma conservada).
- `turbo-spectrum`: o espectro de absorção das excitações do turbo_davidson.x (indique o arquivo `.eigen`).
- `oscdft`: as matrizes de ocupação dos orbitais indicados numa entrada OS-CDFT (`--oscdft-input`), com os seus
  autovalores; `oscdft-et`: o acoplamento eletrônico |H_ab| de uma transferência de elétron entre dois cálculos
  com vínculo (`--final`).
- `wannier2pw`: funções de Wannier do Wannier90 como projetores de Hubbard, o arquivo `.hub1` que o pw.x lê com
  `HUBBARD {wf}` (`--wan2hub`, `--exclude-ks-bands`, `--u-folder`).

## Ferramentas e interfaces do ABACUS

O comando `scivelyx-dft abacus-tools PROGRAMA ARQUIVOS` faz o que as ferramentas e interfaces do ABACUS fazem:

- `absorption`: a função dielétrica ou a condutividade (`--kind epsilon|sigma`) de um cálculo de TDDFT em tempo
  real, a partir do dipolo ou da corrente (`--source`), com os arquivos de campo (`--efield 2:efield_0.txt`), o passo
  de tempo (`--dt`, fs) e o volume (`--volume`, Bohr³); `legacy-absorption` grava a absorção antiga do abacus-plot.
- `projection`: a projeção dos estados propagados no estado fundamental (pasta `OUT.*`, `--k`, `--steps`).
- `tdofdft-kinetic`: a energia cinética do projétil ao longo de um cálculo TDOFDFT (o seu `STRU` acumulado).
- `selective`: as estruturas deslocadas dos átomos escolhidos com `--atoms`; com `--logs`, o FORCE_SETS dos seus
  cálculos para o phonopy.
- `nao-spillage` (um arquivo `orb_matrix` e o `ORBITAL_RESULTS.txt` do SIAB, `--levels '0:1,1:1;0:2,1:2'`) e
  `nao-optimise` (os mesmos níveis, otimizados pelo SciVelyx DFT): spillages e o arquivo `.orb`; `qo`: os autovalores
  dos orbitais quase atômicos de um cálculo com `qo_switch`.
- `molden`: o arquivo Molden de um cálculo LCAO no Γ para o Multiwfn; `deepmd`: os dados de treino do DeePMD-kit de
  um cálculo scf, md ou relax (`--kind`); `deeph`: o conjunto de dados do DeepH; `atat-input` e `atat-results`: os
  passos do `runstruct_abacus` do ATAT; `candela-pdf` e `candela-msd`: a distribuição de pares, o fator de estrutura
  e o deslocamento quadrático médio do CANDELA para um cálculo de MD.
