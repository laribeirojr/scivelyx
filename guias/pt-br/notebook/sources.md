# Fontes

## Adicionando fontes

- **File ▸ Add file…** (Ctrl+Shift+O), ou arraste arquivos para a janela: vários de uma vez são lidos em segundo
  plano.
- **Web address**: uma página é lida como texto; um endereço do YouTube usa as legendas (ou o áudio, se você
  permitir).
- **Paste text**: qualquer coisa que você copiar.
- **Add sources from another notebook**, e **Note as source** para transformar uma nota sua em fonte.

O mesmo arquivo nunca é adicionado duas vezes. Uma fonte que não pôde ser lida fica na lista com o motivo; **File ▸
Retry the items that failed** tenta de novo.

## O que pode ser fonte

| Tipo | Arquivos |
|---|---|
| Documentos | PDF (PDFs digitalizados por OCR, opcional), Word (`.docx`, `.doc`), OpenDocument, RTF, EPUB, HTML, Markdown, LaTeX, texto simples |
| Slides e tabelas | PowerPoint, slides OpenDocument, planilhas do Excel e OpenDocument, CSV e TSV |
| Referências | BibTeX e RIS |
| Imagens | PNG, JPEG, TIFF, WebP… lidas por OCR (opcional) |
| Áudio e vídeo | gravações, aulas, podcasts, legendas, YouTube (veja [Áudio e vídeo]({{ROOT}}notebook/docs/media/)) |
| A suíte e a computação | projetos do SciVelyx Graphs, cadernos do SciVelyx Math, cadernos Jupyter, scripts e os inputs e outputs simples de programas de simulação |

## O texto da fonte

Cada fonte é dividida em passagens que guardam a página, a célula ou o tempo. **Source text** mostra a fonte inteira
com a passagem citada em destaque; **Open the original file** a abre no programa dela, na página quando possível.

![O texto da fonte com a passagem citada em destaque.]({{AROOT}}assets/notebook/viewer.webp)

## Pastas, etiquetas e sincronização

O botão direito sobre uma fonte oferece **Folder and tags…** para agrupar fontes. Um caderno numa pasta sincronizada
fica protegido: os arquivos são escritos com um nome temporário e depois renomeados, e **File ▸ Check synchronisation
(Google Drive)** acha cópias de conflito e arquivos sincronizados pela metade.
