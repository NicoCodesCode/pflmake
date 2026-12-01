# pflmake

Build a portfolio (DOCX + PDF) from a Word template and a folder of images.

Made for university coursework portfolios, but nothing in it is specific to
universities: your layout, logos and fixed text live in your own template,
and any placeholder you add to it becomes a question the tool asks.

> **Status:** work in progress. Windows only for now.

## How it works

1. You keep a Word template with `{{ placeholders }}` for the parts that change.
2. The tool reads a class folder: images, intro and conclusion text files, and
   a saved config.
3. [docxtpl](https://docxtpl.readthedocs.io/) fills the template.
4. Microsoft Word (via COM) updates the table of contents and saves the DOCX
   and PDF, so page numbers are correct.

## Install

Requires Windows and Microsoft Word.

```
winget install --id=astral-sh.uv -e
uv tool install git+https://github.com/NicoCodesCode/pflmake
pflmake doctor
```

## Usage

```
pflmake "D:\uni\physics 2"
pflmake "D:\uni\physics 2" --template "D:\uni\my-template.docx"
```

The template is the first one found of: `--template`, `template.docx` in the
class folder, or your default at `%APPDATA%\pflmake\template.docx`.

## Class folder layout

```
physics 2/
├── config.yaml        # created by the tool
├── intro.txt          # paragraphs separated by a blank line
├── conclusion.txt
├── images/
│   ├── 01_Free_Fall.jpg
│   └── 02_Pendulum.jpg
└── output/            # portfolio.docx and portfolio.pdf appear here
```

- Images are ordered by filename. The number prefix sets the order and is
  removed from the title: `01_Free_Fall.jpg` becomes "Free Fall".
- Photos are rotated according to their EXIF data and scaled to fit the page.

## Template placeholders

Any `{{ name }}` you put in the template becomes a question (answers are saved
in the class folder's `config.yaml`). Three names are reserved:

- `works`: loop over the images, with `{{ w.title }}` and `{{ w.image }}`
- `intro`, `conclusion`: loop over the paragraphs of `intro.txt` / `conclusion.txt`

## Tips for writing the template

- Type each placeholder in one go. Word can split text into several runs,
  which makes docxtpl miss the placeholder. If one is not replaced, retype it
  or paste it as plain text.
- Keep the table of contents as a normal Word TOC field.