# Instalação

O SciVelyx DFT roda no Windows 10 e 11 (64 bits), no macOS 11 ou mais novo (Apple silicon e Intel) e no Linux
x86_64. O programa é independente: não precisa de nenhuma outra aplicação SciVelyx. Para editar os resultados como
gráficos, instale também o SciVelyx Graphs (instalador próprio); **Calculation ▸ Send the results to SciVelyx Graphs**
(Ctrl+G) os abre lá. As trajetórias vão para o SciVelyx MD do mesmo jeito (Ctrl+M).

Os instaladores da versão {{DFT_VERSION}} estão em preparação. Quando forem publicados, a
[página do SciVelyx DFT]({{ROOT}}dft/#download) terá os links; até lá, os arquivos abaixo são os que virão.

| Sistema | Arquivo | Observações |
|---|---|---|
| Windows | `SciVelyx-DFT-<versão>-windows-x64-setup.exe` | Instala para o seu usuário sem direitos de administrador (ou para todos). Menu Iniciar, ícone opcional na área de trabalho, `scivelyx-dft` opcional no PATH, “Abrir com” para inputs, outputs e estruturas, desinstalador. |
| Windows, sem instalar | `SciVelyx-DFT-<versão>-windows-x64-portable.zip` | Descompacte em qualquer pasta e rode `SciVelyx-DFT.exe`. |
| macOS, Apple silicon | `SciVelyx-DFT-<versão>-macos-arm64.dmg` | M1, M2, M3, M4… |
| macOS, Intel | `SciVelyx-DFT-<versão>-macos-x86_64.dmg` | |
| Linux | `SciVelyx-DFT-<versão>-linux-x86_64.AppImage` | Um arquivo para a maioria das distribuições. |
| Linux, pasta simples | `SciVelyx-DFT-<versão>-linux-x86_64.tar.gz` | Não precisa de FUSE. |

Cada versão publica `SHA256SUMS.txt` com as somas de verificação dos seus arquivos.

## Windows

1. Rode o `…-setup.exe`.
2. As versões de teste ainda não têm assinatura de código. Se o Windows SmartScreen disser “O Windows protegeu o
   computador”, clique em **Mais informações → Executar assim mesmo**.
3. Abra o SciVelyx DFT pelo menu Iniciar. Para remover: Configurações → Aplicativos.

## macOS

1. Abra o `.dmg` e arraste o **SciVelyx DFT** para **Aplicativos**.
2. As versões de teste ainda não são assinadas com um Apple Developer ID. Na primeira vez, clique com Control (ou com
   o botão direito) no app em Aplicativos e escolha **Abrir**, e depois **Abrir** de novo. No macOS 15 ou mais novo,
   se isso não aparecer: Ajustes do Sistema → **Privacidade e Segurança** → **Abrir Mesmo Assim**.

## Linux

- **AppImage:** `chmod +x SciVelyx-DFT-*.AppImage` e depois execute. Distribuições mais antigas precisam do pacote
  FUSE 2 (`libfuse2` no Debian e no Ubuntu, `fuse-libs` no Fedora); sem FUSE, use o tar.gz.
- **tar.gz:** descompacte e rode `SciVelyx-DFT/SciVelyx-DFT`; a linha de comando é `SciVelyx-DFT/scivelyx-dft`.
- O AppImage também roda a linha de comando: `./SciVelyx-DFT-*.AppImage scivelyx-dft versions`.

## Conferir a instalação

```bash
scivelyx-dft --version
scivelyx-dft versions      # todas as bibliotecas dentro do programa
```

## Programas que você pode acrescentar

Ler, editar e analisar arquivos não precisa de mais nada. Algumas funções usam programas que você mesmo instala:

| Programa | Para |
|---|---|
| SIESTA, Quantum ESPRESSO, VASP, CASTEP, FHI-aims, CP2K, ABACUS | rodar cálculos pela janela; **Run ▸ Programs of the codes** os encontra ou deixa você escolhê-los |
| Uma fila (Slurm, PBS, Torque) e ssh | enviar rodadas para um cluster ou outro computador |
| Um modelo de linguagem local (baixado pelo painel da Mio, ou Ollama, LM Studio, llama-server) | respostas da Mio com as suas palavras; sem modelo, a Mio responde pelas suas regras |

O programa não precisa de conta e não envia nada a lugar nenhum. A rede só é usada para o que você inicia, como
estruturas da web ou um conector da Mio que você ligou.
