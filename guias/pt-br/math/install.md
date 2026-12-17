# Instalação

O SciVelyx Math roda no Windows 10 e 11 (64 bits), no macOS 11 ou mais novo (Apple silicon e Intel) e no Linux
x86_64. O programa é independente: não precisa de nenhuma outra aplicação SciVelyx. Para editar gráficos e tabelas,
instale também o SciVelyx Graphs (instalador próprio); o botão **Send to SciVelyx Graphs** abaixo de cada gráfico o
abre lá.

Os instaladores do SciVelyx Math estão em preparação. Eles seguem os outros aplicativos da suíte: um instalador e um
zip portátil para Windows, uma imagem de disco para Macs com Apple silicon e outra para Intel, um AppImage e um tar.gz
para Linux, com `SHA256SUMS.txt`. Quando forem publicados, a [página do SciVelyx Math]({{ROOT}}math/#download) terá os
links e esta página listará os arquivos.

## Windows

1. Rode o instalador.
2. As versões de teste ainda não têm assinatura de código. Se o Windows SmartScreen disser “O Windows protegeu o
   computador”, clique em **Mais informações → Executar assim mesmo**.
3. Abra o SciVelyx Math pelo menu Iniciar. Para remover: Configurações → Aplicativos.

## macOS

1. Abra o `.dmg` e arraste o **SciVelyx Math** para **Aplicativos**.
2. Na primeira vez, clique com Control (ou com o botão direito) no app em Aplicativos e escolha **Abrir**, e depois
   **Abrir** de novo. No macOS 15 ou mais novo, se isso não aparecer: Ajustes do Sistema → **Privacidade e
   Segurança** → **Abrir Mesmo Assim**.

## Linux

- **AppImage:** torne-o executável (`chmod +x`) e execute. Sem FUSE, use o tar.gz.
- **tar.gz:** descompacte e rode o programa da pasta.

## Conferir a instalação

```bash
scivelyx-math --version
scivelyx-math selftest     # calcula alguns resultados e confere a instalação
```

## Programas que você pode acrescentar

O SciVelyx Math faz a matemática sozinho. Algumas funções usam programas que você mesmo instala:

| Programa | Para |
|---|---|
| GNU Octave, Scilab | células `%%octave` e `%%scilab`, arquivos `.m` e `.sce`, arquivos do Xcos do próprio Scilab |
| Um compilador C e o gfortran | compilar o código C e Fortran gerado a partir de fórmulas |
| Um modelo de linguagem local (baixado pelo painel da Mio, ou Ollama, LM Studio, llama-server) | respostas da Mio com as suas palavras |

O programa não precisa de conta e não envia nada a lugar nenhum.
