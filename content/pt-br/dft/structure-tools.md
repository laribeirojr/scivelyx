# Ferramentas de estrutura e de modelos

Ferramentas cristalográficas e de modelagem na tradição do VESTA, do p4vasp, do BURAI e do GDIS.

## Ferramentas cristalográficas do VESTA

Análise ▸ VESTA trabalha sobre o editor de estrutura:

- **Elipsoides de deslocamento** a partir do CIF de onde veio a estrutura (U_iso, B_iso, U_ij, B_ij ou β_ij), com
  50 % de probabilidade; U_ij, U_eq, B_eq e os eixos do elipsoide do átomo selecionado aparecem sob as medidas.
- **Superfícies pontilhadas** (esferas de van der Waals), um **contorno** em intervalos fracionários (0 1 0 1 0 1
  desenha todos os átomos nas faces e vértices da célula, como o VESTA), a **vista** ao longo de [u v w] ou normal a
  (h k l), e **outras fases** na mesma imagem.
- **Mapas de Fourier, de Patterson e de densidade do modelo** do cristal abrem como grades (seções, isossuperfícies,
  exportação); a **busca de picos** lista os máximos da grade atual.
- A **análise de PBC** dá o caráter F, S ou K de Hartman–Perdok de cada face; com cargas iônicas (p. ex. `Na 1 Cl -1`)
  uma fatia com dipolo ao longo da normal não conta. **Macla** acrescenta a imagem especular da forma do cristal.
- **Animar os passos** reproduz uma relaxação ou uma dinâmica; **Salvar a imagem** grava PNG, JPEG, BMP, TIFF, PPM,
  GIF, WebP, TGA, SVG, EPS, PS, PDF ou TeX.

A linha de comando do VESTA também funciona:

```sh
scivelyx-dft vesta -nogui -open BaSO4.cif -style ellipsoids -view hkl=0,0,1 -export_img scale=2 barite.png -calcf
scivelyx-dft vesta -open rutile.cif -list bond -save format=rietan rutile.ins
```

![Um mapa de Fourier do rutilo: a estrutura, a isossuperfície e um corte por um plano da rede.]({{AROOT}}assets/dft/fourier-map-rutile.webp)

## Ferramentas de modelo (p4vasp, BURAI, GDIS)

O editor de estrutura também faz o que o p4vasp, o BURAI e o GDIS fazem com um modelo:

- **Construir ▸ Modelo**: girar o grupo de um lado da ligação selecionada (selecione os dois átomos; gira o lado do
  segundo), esconder os átomos selecionados e mostrá-los de novo, tornar átomos fantasmas (funções de base sem núcleo,
  para correções de counterpoise; SIESTA, CP2K e FHI-aims) e escrever uma busca de estado de transição do CASTEP a
  partir da estrutura do editor (o reagente) e de um arquivo com o produto.
- **Com o mouse**: o menu do botão direito na imagem põe um átomo sob o mouse, renomeia ou apaga os átomos
  selecionados; a tecla Delete os apaga.
- **Análise ▸ Modelo**: a forma BFDH do cristal, a busca de ligações entre dois elementos numa faixa de distâncias e
  as superfícies de van der Waals, acessível ao solvente, excluída do solvente (Connolly) e de Hirshfeld (colorida por
  d_norm: vermelho onde os vizinhos estão mais perto que a soma dos raios de van der Waals).
- **Exibir**: várias vistas ao mesmo tempo, pontos de passagem da câmera, um filme da vista (GIF, ou MP4 com o
  ffmpeg) e a tabela de elementos, onde a cor e o raio de cada elemento podem ser mudados.

A aba **Forças dos átomos** de uma saída mostra as forças nos átomos que você indicar (p. ex. `1 3-5`) em cada passo,
e a aba **Pontos k** mostra os pontos k da execução na zona de Brillouin.

Uma entrada do pw.x tem a aba **Settings**, como no app AiiDAlab QE: metal ou isolante e o alargamento, magnetismo (um
momento inicial por espécie, ou um momento total), acoplamento spin–órbita, U de Hubbard por espécie e uma correção de
van der Waals (Grimme D2 ou D3, Tkatchenko–Scheffler, XDM, MBD, vdW-DF, rVV10). "Write into the input" muda o texto.

![Uma placa com um adsorbato montada no editor de estruturas, com a tabela de átomos.]({{AROOT}}assets/dft/build-slab-adsorbate.webp)

## Ferramentas do p4vasp: matriz Z, xmgrace e o banco de dados

Três ferramentas do p4vasp:

- **Submatriz Z** (Construir ▸ Modelo ▸ Submatriz Z dos átomos selecionados): selecione os átomos de um grupo na
  ordem desejada e mude, na tabela, um comprimento de ligação, um ângulo ou uma torção; depois clique em Aplicar. O
  grupo se move; os outros átomos ficam onde estão. A convenção é a do SIESTA, então o mesmo bloco pode ir para um
  fdf (`scivelyx-dft p4vasp zmatrix … --fdf`).
- **xmgrace** (Arquivo ▸ Exportar o gráfico para o xmgrace): o gráfico da aba atual como projeto do Grace (`.agr`),
  com legendas, estilos de linha, símbolos, cores, rótulos e limites.
- **Banco de dados de cálculos** (Arquivo ▸ Banco de dados de cálculos): adicione pastas e o SciVelyx DFT indexa as
  saídas dos sete códigos num arquivo SQLite. Busque por código, tipo de cálculo, elementos, fórmula, energia por
  átomo ou texto no caminho; um clique duplo numa linha abre o cálculo. No terminal: `scivelyx-dft p4vasp db
  calculations.sqlite scan ~/runs`, depois `… search --elements "Si O" --order energy_per_atom`.

Do vaspout.h5 do VASP 6, as calculadoras elétron–fônon (renormalização do gap, autoenergias, transporte) são lidas uma
a uma, como o py4vasp as lê, e um NEB cujas pastas de imagem têm só o vaspout.h5 abre como caminho de reação.

## As ferramentas do GDIS

**Arquivo ▸ Abrir** e **Salvar como** conhecem os tipos de arquivo do GDIS: entradas, arquivos de reinício e
saídas do GULP (com grupos espaciais, cascas, placas e várias configurações), XTL, CSSR, Biograf BGF, Tripos mol2,
`.gro` do GROMACS, `CONFIG` do DL_POLY, coordenadas do DMol3, MARVIN, entradas e saídas do GAMESS, MOPAC, NWChem e
ABINIT, `.cel` do PowderCell, DIFFaX e OFF do Geomview. Uma saída abre na sua última estrutura.

**Construir ▸ GDIS**:

- **Biblioteca de cristais**: procure entre 39 cristais pelo nome, fórmula, mineral ou grupo espacial; o cristal é
  construído a partir do grupo espacial e das posições de Wyckoff. **Adicionar a estrutura à biblioteca** guarda o
  cristal atual na sua própria lista.
- **Inicializador de MD**: uma caixa cheia de cópias da molécula atual em posições e orientações aleatórias, numa
  densidade ou numa caixa que você dá, sem dois átomos de moléculas diferentes mais perto que a tolerância. Se o
  Packmol estiver instalado, a linha de comando e os scripts podem executá-lo no mesmo pedido.
- **Docking**: um adsorbato (um arquivo que você escolhe) colocado sobre a superfície atual numa grade de posições,
  alturas e orientações; cada posição recebe a sua energia de van der Waals do UFF, a lista é ordenada e um duplo
  clique a abre.

**Análise ▸ GDIS**:

- **Resultados do USPEX**: a tabela de uma pasta de resultados (geração, ID, fórmula, energia, energia por átomo,
  volume, grupo espacial, origem) e o gráfico da energia por átomo pela geração, com a melhor de cada uma; um duplo
  clique abre a estrutura.
- **Estruturas e energias de uma saída**: cada estrutura de uma saída do GULP, GAMESS, MOPAC, NWChem, ABINIT ou
  MARVIN e as suas energias.
