# Instalação

O SciVelyx Notebook roda no Windows 10 e 11 (64 bits), no macOS 11 ou mais novo (Apple silicon e Intel) e no Linux
x86_64. É independente: não precisa de nenhuma outra aplicação SciVelyx. O SciVelyx Graphs e o SciVelyx Math, se
instalados, abrem as tabelas e os cadernos enviados a eles.

Os instaladores da versão {{NOTEBOOK_VERSION}} estão em preparação. Quando forem publicados, a
[página do SciVelyx Notebook]({{ROOT}}notebook/#download) terá os links; até lá, os arquivos abaixo são os que virão.

| Sistema | Arquivo | Observações |
|---|---|---|
| Windows | `SciVelyx-Notebook-<versão>-windows-x64-setup.exe` | Instala para o seu usuário sem direitos de administrador (ou para todos). Menu Iniciar, ícone e PATH opcionais, desinstalador. |
| Windows, sem instalar | `SciVelyx-Notebook-<versão>-windows-x64-portable.zip` | Descompacte em qualquer pasta e rode o programa. |
| macOS | `SciVelyx-Notebook-<versão>-macos-arm64.dmg`, `…-macos-x86_64.dmg` | Apple silicon e Intel. |
| Linux | `SciVelyx-Notebook-<versão>-linux-x86_64.tar.gz`, `….AppImage` | O tar.gz traz o `install.sh`. |

## Windows

1. Rode o `…-setup.exe`. A licença aparece primeiro.
2. As versões de teste ainda não têm assinatura de código. Se o Windows SmartScreen disser “O Windows protegeu o
   computador”, clique em **Mais informações → Executar assim mesmo**.

## macOS

1. Abra o `.dmg` e arraste o **SciVelyx Notebook** para **Aplicativos**.
2. Na primeira vez, clique com Control no app e escolha **Abrir**, e depois **Abrir** de novo. No macOS 15 ou mais
   novo, se isso não aparecer: Ajustes do Sistema → **Privacidade e Segurança** → **Abrir Mesmo Assim**.

## Linux

Descompacte o tar.gz e rode `./install.sh` na pasta: ele cria a entrada no menu e o comando `scivelyx-notebook` em
`~/.local/bin`, sem root. `./install.sh --remove` desfaz. O AppImage roda como está (antes, `chmod +x`).

## Conferir a instalação

```bash
scivelyx-notebook selftest
```

## O que vem depois, pelo programa

Os modelos não vêm nos instaladores. Cada um é baixado uma vez, depois do seu sim, pelo programa (menu Mio) ou pela
linha de comando: o modelo de linguagem da Mio, o da busca por significado, o de fala para texto e as vozes. Veja
[Modelos no seu computador]({{ROOT}}notebook/docs/models/). O ffmpeg é necessário para fontes de áudio e vídeo.
