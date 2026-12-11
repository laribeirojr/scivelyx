# Cálculos

## Neste computador

Run ▸ Run the current input (F5) roda o input da aba atual com o seu programa do código (Run ▸ Programs of the
codes… diz qual foi achado, ou deixa escolher); Run with processes and threads (Shift+F5) o inicia com processos MPI
e threads OpenMP. O cálculo aparece no painel Runs com o progresso; Stop the selected run (Ctrl+.) e Continue the
selected run (restart) agem sobre ele. Os arquivos de que o input precisa (pseudopotenciais, arquivos incluídos) são
verificados antes de começar. No terminal: `scivelyx-dft run INPUT -n 4`.

![Uma relaxação do pw.x rodando a partir da janela: o progresso no painel Runs, energia e forças ao longo do cálculo.]({{AROOT}}assets/dft/runs-live-pwx-relax.webp)

## Num cluster

Run ▸ Submit to a queue or another computer… (Ctrl+F5) escreve o script de fila (Slurm, PBS ou Torque, ou um script
de shell simples) e o submete aqui ou por ssh; Write the batch script… só o escreve. No terminal: `scivelyx-dft
submit INPUT --scheduler slurm --host usuario@cluster`; `scivelyx-dft jobs PASTA` lista os cálculos registrados numa
pasta.

![Envio para uma fila Slurm por ssh: as opções e o script de lote que será enviado.]({{AROOT}}assets/dft/submit-dialog-slurm.webp)

## Filas, buscas e arquivos

- **Executar ▸ Adicionar a entrada atual à fila** põe a entrada numa fila que roda os trabalhos um depois do outro
  neste computador. Um trabalho que falha não interrompe os outros. **Executar ▸ Fila de trabalhos** mostra
  cada trabalho com a cor do seu estado; dá para retirar um trabalho em espera ou parar o que está rodando. No
  terminal: `scivelyx-dft queue relax/pw.in scf/pw.in`.
- **Executar ▸ Buscar os cálculos** encontra os cálculos registrados na pasta por texto, estado e código.
- **Executar ▸ Arquivar a pasta de um cálculo** grava um zip do cálculo com `provenance.json`: o registro do
  cálculo, o código e o SHA-256 de cada arquivo. Arquivos de reinício, funções de onda e densidades ficam de fora.
- **Cálculo ▸ Entrada do pw.x com um protocolo** grava uma entrada do pw.x com os ajustes fast, balanced ou
  stringent do app AiiDAlab QE: malha k, limiares e smearing. Os cortes vêm da sua tabela de cortes recomendados
  (Arquivo ▸ Configurações).
