# Análises do SIESTA

O SciVelyx DFT traz as análises dos programas da pasta Util do SIESTA e os seus próprios diagnósticos de rodadas do SIESTA.

Analysis ▸ SIESTA analyses lê uma conta do SIESTA terminada (o `.out` atual e os arquivos que o SIESTA gravou ao lado
dele) e responde às perguntas de toda conta. As mesmas análises estão no terminal
(`scivelyx-dft siesta-post …`), nos scripts (`siesta_analysis`, `hsx`) e na Mio ("por que o SCF oscila?"). Cada
relatório pode ser copiado, e sua tabela salva para o SciVelyx Graphs.

- **Run report**: se a conta terminou e se o SCF de cada passo convergiu, o critério da relaxação, as partes da
  energia, o tempo por rotina e cada aviso da saída explicado.
- **SCF diagnosis**: o histórico de dDmax classificado como convergido, lento, estagnado, oscilante ou divergente,
  e as mudanças do manual propostas como linhas do input (SCF.Mixer.Weight menor, SCF.Mixer.History mais longo,
  ElectronicTemperature para metais e superfícies). `scivelyx-dft siesta-post scf bad.out -o fixed.fdf` grava o
  input mudado.
- **Relaxation review** e **Next input from the last structure**: energia, maior força, pressão e célula ao longo da
  conta. O próximo input mantém todas as opções da conta e usa a última estrutura. **MD review**: temperatura,
  energias e a deriva de E_tot do arquivo `.MDE` (WriteMDHistory T). A trajetória vai para XYZ estendido com
  `siesta-post md --xyz`.
- **Magnetism**: momentos por átomo e por orbital (WriteMullikenPop 1), vetores nas contas não colineares, e a ordem
  magnética comparada com o DM.InitSpin. Os parâmetros de troca do TB2J entram quando o
  `TB2J_results/exchange.out` está ao lado da conta, com J₀ e a temperatura de Curie de campo médio.
- **Polarization and Born charges**: a polarização de fase de Berry no ramo mais perto de zero, o seu quantum e os
  valores em e·Bohr por célula e em C/m². As cargas de Born vêm do arquivo `.BC` (BornCharge T) ou de duas contas
  com um átomo deslocado. No terminal, `siesta-post born … --fc … --eps …` dá o desdobramento LO–TO.
- **DFT+U**: U e J como o SIESTA usou, E_DFT+U e a matriz de ocupação de cada camada corrigida por spin, a partir
  do `.HSX` e do `.DM` da conta.
- **RT-TDDFT spectrum**: o dipolo depois que um campo é desligado, o espectro de absorção, a polarizabilidade
  estática e a verificação de que a energia total fica constante. O dipolo só é usado até o instante em que a
  energia começa a derivar.
- **Bond orders, COOP and COHP**: a ordem de ligação de Mayer, a população de recobrimento (o COOP integrado até o
  nível de Fermi) e o COHP integrado de cada ligação, a partir do `.HSX` e do `.DM`.
- **Bands from the Hamiltonian (HSX)**: o H e o S do SIESTA dão as bandas em qualquer caminho, a DOS e a PDOS em
  qualquer malha k, fat bands, velocidades de banda, massas efetivas, uma superfície de Fermi (BXSF) e a textura de
  spin das contas com spin–órbita, sem rodar o SIESTA de novo (salve o HSX com SaveHS T).
- **Wannier90 check**: o `.win`, o `.nnkp`, o `.amn`, o `.mmn` e o `.eig` conferidos entre si, os espalhamentos e as
  bandas interpoladas comparadas com as do SIESTA.
- **Optics**: ε₂ do OpticalCalculation, ε₁ por Kramers–Kronig, as constantes ópticas e uma tesoura opcional.
- **Work function**: a média planar do potencial eletrostático (SaveElectrostaticPotential T), o nível de vácuo e a
  função trabalho de cada face, e o dipolo que o degrau entre elas indica.
- **Transport**: contas do TBtrans em várias tensões, com a corrente, a condutância em tensão zero e seus
  autocanais. A corrente conta os dois canais de spin; o TBtrans imprime um canal de uma conta sem spin.
- **STM**: imagens de altura constante e de corrente constante a partir do arquivo `.LDOS`, e espectros de STS numa
  posição da ponta a partir do `.HSX` e dos arquivos `.ion`.
- **Compare the open SIESTA runs**: energias, níveis de Fermi, forças, pressões, momentos e estruturas lado a lado,
  e as palavras-chave do input que diferem, com uma nota sobre o que cada diferença muda.

![O diagnóstico de um SCF do SIESTA que não convergiu, com as mudanças que ele propõe.]({{AROOT}}assets/dft/siesta-scf-diagnosis.webp)
