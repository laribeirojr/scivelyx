# Inputs

## Um input novo

File ▸ New input… (Ctrl+N) pede o código, a tarefa (scf, relax, vc-relax, md, bands), a estrutura (a da aba atual,
ou um arquivo), a malha de pontos k, a pasta e o rótulo, e grava um input completo a partir do modelo do programa:
para o SIESTA um .fdf; para o Quantum ESPRESSO um input do pw.x; para o VASP INCAR, POSCAR e KPOINTS; para o CASTEP
.param e .cell; para o FHI-aims control.in e geometry.in; para o CP2K um .inp; para o ABACUS INPUT, STRU e KPT. O
mesmo no terminal: `scivelyx-dft new CÓDIGO TAREFA ESTRUTURA --kmesh 4 4 4 --label si -o pasta`, com
`--set CHAVE=VALOR` para os campos do formulário do código.

A Mio prepara os mesmos inputs a partir de uma frase: "crie um input de relax do QE com malha 6x6x6 e ecutwfc 50"
(veja Mio).

![O assistente de tarefas de um input novo do SIESTA: tarefa, malha de pontos k, corte, base, spin, relaxação e dinâmica molecular.]({{AROOT}}assets/dft/siesta-task-wizard.webp)

## O editor e as verificações

Um input abre num editor com um formulário dos parâmetros principais ao lado do texto; mudar um muda o outro. Os
problemas são achados enquanto você digita e listados com a linha: palavras-chave desconhecidas (com a mais próxima
conhecida), valores do tipo errado, blocos que faltam, espécies sem pseudopotencial, arquivos que não existem (o
%include de um fdf é lido da pasta do arquivo). Calculation ▸ Check the input (F7) lista de novo; `scivelyx-dft check
ARQUIVO` mostra no terminal e termina com código de erro quando há erros.

![Um input do pw.x com os problemas sublinhados enquanto você digita e listados na aba Problems.]({{AROOT}}assets/dft/problems.webp)

## O formulário do PWgui de um input do pw.x

Um input do pw.x tem também a aba **PWgui**: as páginas, namelists e variáveis do PWgui, lidas da sua instalação do
QE (`share/GUI/PWgui`), com a ajuda do próprio PWgui ao lado de cada campo. Os campos que não se aplicam ficam
desativados como no PWgui: a página Cell numa relaxação sem célula variável, a tabela de pontos k numa malha
automática, as variáveis de spin sem `nspin = 2`. Os cards são tabelas (espécies, posições com os if_pos, pontos k,
célula, vínculos, ocupações, velocidades, forças, Hubbard); editar uma célula reescreve o input.

![O formulário ao lado do texto de um input do pw.x: os dois editam o mesmo arquivo.]({{AROOT}}assets/dft/pw-input-form.webp)

## Converter uma estrutura

Calculation ▸ Convert the structure to… grava a estrutura da aba atual como input de outro código;
`scivelyx-dft convert ARQUIVO --to qe --kmesh 6 6 6` faz o mesmo no terminal, e `--template` mantém os parâmetros de
um input que você já tem.

## Pontos k e caminhos de bandas

`scivelyx-dft kmesh ARQUIVO --spacing 0.2` dá uma malha de Monkhorst–Pack a partir de um espaçamento k e os pontos
irredutíveis. Calculation ▸ Band path and Brillouin zone (Ctrl+K) e `scivelyx-dft kpath ARQUIVO --code siesta` dão o
caminho de pontos especiais da rede da estrutura, na sintaxe de cada código.

Há quatro convenções: Setyawan–Curtarolo, Hinuma, Bradley–Cracknell (a padrão do sumo) e Latimer–Munro
(`--convention bradley-cracknell`). `scivelyx-dft sumo kgen ARQUIVO` grava o `KPOINTS_band` do sumo-kgen.

![O caminho de bandas na zona de Brillouin de uma célula fcc, com os pontos especiais e o cartão K_POINTS que ele escreve.]({{AROOT}}assets/dft/kpath-dialog.webp)

## Estruturas: formatos, a vista OpenGL, o fdf que você grava

Arquivos `case.struct` do WIEN2k e inputs (`.d12`) e `fort.34` do CRYSTAL abrem como os outros arquivos de
estrutura. No editor de estruturas, View ▸ Interactive OpenGL view of the model troca a figura por uma vista 3D ao
vivo: arraste para girar, a roda para o zoom, um clique seleciona um átomo, Ctrl + arrastar move os átomos
selecionados. O quadro "SIESTA fdf written with" escolhe como um `.fdf` gravado dá a estrutura: coordenadas em Å,
Bohr, fracionárias, cartesianas escaladas ou uma matriz Z; a rede como vetores ou parâmetros; Å ou Bohr.

![A vista OpenGL interativa de uma estrutura ao lado da tabela de átomos.]({{AROOT}}assets/dft/opengl-view.webp)

## Ferramentas do SIESTA

Calculation ▸ SIESTA tools reúne o que ajuda a acertar um input do SIESTA antes da conta. As mesmas
ferramentas estão no terminal (`scivelyx-dft siesta-pre …`), nos scripts e na Mio.

- **New input for a task…** grava um input para uma de doze tarefas: scf, relax (CG, Broyden ou FIRE, com átomos
  fixos), vc-relax (pressão alvo), md (Verlet, Nosé, Parrinello–Rahman, Nosé–Parrinello–Rahman, Anneal), fc
  (constantes de força para o Vibra), bands (o caminho da célula), pdos, ldos, optical, polarization (fase de Berry),
  wannier (para o Wannier90) e tddft (RT-TDDFT). Qualquer tarefa pode ter spin polarizado, não colinear ou
  spin–órbita, com momentos iniciais e DFT+U. Sem malha k, a malha vem de um espaçamento k, com um ponto ao longo do
  vácuo. O input é gravado ao lado da estrutura, com os pseudopotenciais. No terminal:
  `scivelyx-dft siesta-pre task si.fdf bands --kgrid 4 4 4 -o bands.fdf`.
- **Estimate the run** dá o tamanho da conta antes de rodar: átomos, orbitais por espécie, a malha real que o SIESTA
  vai usar (MeshCutoff pedido e usado) e a malha k com o k-cutoff efetivo. São as regras do próprio SIESTA,
  conferidas em 15 células. `scivelyx-dft siesta-pre estimate si.fdf`.
- **Pseudopotentials of the input** lê o pseudopotencial de cada espécie (psml ou psf). Dá o elemento, a valência, o
  funcional, se é escalar ou totalmente relativístico, a correção de caroço e as camadas. Aponta arquivo que falta,
  elemento errado, funcional diferente do input e spin–órbita sem pseudopotencial totalmente relativístico (o SIESTA
  para com "The PSML file does not contain lj projs").
- **Default basis as PAO.Basis** grava a base padrão do SIESTA para o tamanho de base do input como um bloco
  PAO.Basis que você pode mudar depois. Camadas de semicaroço são single-ζ, e o orbital de polarização vai na camada
  de valência mais externa. As contagens batem com o SIESTA para H, O, Si e Fe, de SZ a TZTP.
- **Convergence study…** faz uma série do input atual em MeshCutoff (em Ry), no espaçamento k (em Å⁻¹), em
  PAO.EnergyShift (em Ry) ou em PAO.BasisSize, e pode rodá-la no painel Runs, uma conta depois da outra. Valores que
  dão a mesma malha ou a mesma malha k ficam de fora. **Analyse a convergence study…** dá energia, força e pressão
  contra o parâmetro e propõe o valor mais barato a partir do qual todas as contas mais precisas ficam dentro de
  1 meV/átomo, 0,01 eV/Å e 0,1 GPa. No terminal:
  `scivelyx-dft siesta-pre series si.fdf MeshCutoff 100 150 200 300 -o conv --run`, depois
  `scivelyx-dft siesta-pre analyse conv`.
- **Counterpoise inputs…** grava os cinco inputs da correção de contrapeso do erro de superposição de base: AB, A e B
  com os átomos fantasmas do outro fragmento, e A e B sozinhos. Também grava os pseudopotenciais dos fantasmas.
  `siesta_pre.counterpoise_energy` dá a energia de ligação com e sem a correção.
- **Z-matrix input of the structure** grava as coordenadas de uma molécula como Z-matrix do SIESTA (distâncias,
  ângulos e diedros, na convenção do SIESTA), para uma relaxação manter fixa uma ligação ou um ângulo.
- No terminal há também `siesta-pre slab` (uma superfície com vácuo e correção de dipolo), `siesta-pre kgrid`,
  `siesta-pre mesh`, `siesta-pre wannier-win` (o arquivo .win do Wannier90) e `siesta-pre basis`.

O verificador de inputs (F7, `scivelyx-dft check`) acrescenta os conselhos do próprio SIESTA:
- MeshCutoff baixo demais, e célula variável com MeshCutoff baixo;
- TZDP e TZTP sem polarização não perturbativa (o SIESTA para num segundo ζ degenerado);
- pontos k ao longo do vácuo, e malha k grossa ou anisotrópica;
- superfície sem correção de dipolo, e grades de polarização ao longo do vácuo;
- PDOS sem malha k mais densa, e spin sem momentos iniciais;
- espécie do DFT+U que não existe;
- Wannier90 sem o arquivo .nnkp, e RT-TDDFT sem a conta de inicialização.

Para o Wannier90, a ordem é: `wannier90.x -pp label`, depois o SIESTA, depois copiar `label.eigW` para `label.eig`,
depois `wannier90.x label`. Para o RT-TDDFT, a primeira conta (tarefa tddft) grava as funções de onda iniciais. A
segunda, com o mesmo label (`--label`) e `--tddft-steps`, faz a propagação.

![Um estudo de convergência em pontos k do SIESTA: energia, forças e pressão de cada rodada e a malha convergida.]({{AROOT}}assets/dft/siesta-convergence.webp)

## Estruturas da web e o explorador

**Construir ▸ Estruturas da web** busca no Materials Project (com a sua própria chave de API, definida em Arquivo ▸
Configurações), num banco OPTIMADE (Materials Project, COD, OQMD, Alexandria, Materials Cloud, JARVIS, NOMAD ou
qualquer outro endereço base) ou lê um arquivo de estrutura a partir de um link. Um clique duplo num
resultado abre a estrutura no editor. Só a busca sai do seu computador. Um proxy pode ser definido em Arquivo ▸
Configurações.

**Exibir ▸ Explorador** lista os arquivos de uma pasta; um clique num arquivo de estrutura, numa entrada ou numa
saída mostra sua imagem 3D. **Arquivo ▸ Arquivos recentes** reabre os últimos arquivos abertos. **Construir ▸ Nova
entrada a partir de um quadro do cálculo** cria uma entrada a partir de qualquer passo de uma relaxação ou MD,
mantendo os ajustes do próprio cálculo.
