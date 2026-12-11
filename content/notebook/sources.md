# Sources

## Adding sources

- **File ▸ Add file…** (Ctrl+Shift+O), or drag files onto the window: several at once are read in the background.
- **Web address**: a page is read as text; a YouTube address uses its captions (or its audio, if you allow it).
- **Paste text**: anything you copy.
- **Add sources from another notebook**, and **Note as source** to turn one of your notes into a source.

The same file is never added twice. A source that could not be read stays in the list with its reason; **File ▸ Retry
the items that failed** tries again.

## What can be a source

| Kind | Files |
|---|---|
| Documents | PDF (scanned PDFs by OCR, optional), Word (`.docx`, `.doc`), OpenDocument, RTF, EPUB, HTML, Markdown, LaTeX, plain text |
| Slides and tables | PowerPoint, OpenDocument slides, Excel and OpenDocument spreadsheets, CSV and TSV |
| References | BibTeX and RIS |
| Images | PNG, JPEG, TIFF, WebP… read by OCR (optional) |
| Audio and video | recordings, lectures, podcasts, subtitles, YouTube (see [Audio and video]({{ROOT}}notebook/docs/media/)) |
| The suite and computing | SciVelyx Graphs projects, SciVelyx Math notebooks, Jupyter notebooks, scripts and the plain inputs and outputs of simulation programs |

## The source text

Every source is cut into passages that keep their page, cell or time. **Source text** shows the whole source with the
cited passage highlighted; **Open the original file** opens it in its own program, at the page when it can.

![The source text with the cited passage highlighted.]({{AROOT}}assets/notebook/viewer.webp)

## Folders, tags and synchronisation

Right-click a source for **Folder and tags…** to group sources. A notebook kept in a synced folder is protected: files
are written once under a temporary name and then renamed, and **File ▸ Check synchronisation (Google Drive)** finds
conflict copies and files that are only half synced.
