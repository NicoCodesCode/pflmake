# pflmake

Build a portfolio document (DOCX) from a template and a folder of images.

Made for university coursework portfolios, but nothing in it is specific to
universities: your layout, logos and fixed text live in your own template,
and any placeholder you add to it becomes a question the tool asks.

## How it works

1. Write a template once, with `{{ placeholders }}` for the parts 
   that change. (see "Your template")
2. Make a folder with your coursework images and text files. (see "Folder example")
3. Run `pflmake` on that folder. It asks for the placeholder values it
   doesn't know yet, and saves your answers in `config.yaml` to remember them.
4. [docxtpl](https://docxtpl.readthedocs.io/) fills the template and saves a
   `.docx` in the folder's `output/` directory.

## Requirements

- [uv](https://docs.astral.sh/uv/)
- A `.docx` template written for the tool (see "Your template")
- Any program that can open a DOCX, to finish the document

## Install

```
uv tool install git+https://github.com/NicoCodesCode/pflmake
```

After this, `pflmake` works from any folder. To update later, run
`uv tool upgrade pflmake`.

If uv warns that its `bin` folder is not on your PATH, run
`uv tool update-shell` once and open a new terminal.

## Usage

```
pflmake "C:\uni\physics 2"
pflmake "C:\uni\physics 2" --template "C:\uni\my-template.docx"
pflmake "C:\uni\physics 2" --ask
```

| Option | What it does |
| --- | --- |
| `-t`, `--template` | Use this template file instead of looking for one |
| `-a`, `--ask` | Ask for every placeholder, with the saved answer as the default |

Run `pflmake --help` to see this in the terminal.

## Folder example

```
physics 2/
├── intro.txt
├── conclusion.txt
├── references.txt        (optional)
├── template.docx         (optional, see "Where the template is found")
├── config.yaml           (created by the tool)
├── images/
│   ├── 01_Free_Fall/
│   │   ├── 01.jpg
│   │   └── 02.jpg
│   ├── 02_Pendulum.jpg
│   └── 03_Lenses.png
└── output/               (created by the tool)
    └── physics_2_portfolio.docx
```

The folder can be anywhere on your disk and have any name.

### Text files

- `intro.txt` and `conclusion.txt` are required. `references.txt` is optional.
  Without it, the References section disappears from the document.
- Files are read as UTF-8.
- A blank line starts a new paragraph.
- A single line break inside a paragraph is treated as a space, so you can
  wrap lines in your editor without affecting the result.

### Images

- Every file directly inside `images/` is one work with one image.
- Every subfolder is one work with several images, one per page, in
  filename order. Use `01.jpg`, `02.jpg`, and so on, because `10.jpg` sorts
  before `2.jpg`.
- Works appear in name order, so start names with a number to control the
  order. The number is removed from the title and `_` or `-` become spaces:
  `01_Free_Fall.jpg` becomes "Free Fall".
- Supported formats: `.jpg`, `.jpeg` and `.png`.
- Subfolders with no images are skipped, with a warning.
- Photos stored with a rotation flag (typical of portrait photos copied
  straight from a phone) are rotated upright. Your originals are never
  modified.
- Every image is scaled to fit inside 140 × 170 mm.

### Output

The DOCX is saved as `<folder name>_portfolio.docx` inside `output/`, with
spaces and hyphens in the folder name replaced by underscores. Running the
tool again overwrites it. Close the file in Word first, or the save fails.

## Questions and `config.yaml`

Any placeholder in your template that isn't one of the reserved names below
becomes a question. If your template has `{{ course }}` and `{{ professor }}`,
the tool asks for both. Add `{{ semester }}` later and it starts asking for
that too, with no changes to the tool.

Your answers are saved in `config.yaml` inside the class folder:

- **First run:** asks everything.
- **Later runs:** asks nothing, reuses the saved answers, and lists them so
  you can spot an outdated one.
- **A new placeholder in the template:** asks only for the new one.
- **With `--ask`:** asks everything again, showing each saved answer in
  brackets. Press Enter to keep it.
- **Stale entries** (from placeholders you removed or renamed) are dropped
  from the file automatically.

`config.yaml` is plain text, so you can fix a typo by hand.

## Your template

The template is a normal `.docx` file that you design yourself. It holds
everything that stays the same in every portfolio (name, university, logo,
fonts, margins, headers, footers). Type fixed content normally, and type
changing content as a placeholder in double curly braces.

A working starting point is in `examples/template-example.docx`. It uses fake
text ("Your Name", "Your University") and every placeholder described below.

### Reserved names

These are filled in from the class folder instead of asked:

| Name | Filled in from |
| --- | --- |
| `intro` | Paragraphs of `intro.txt` |
| `conclusion` | Paragraphs of `conclusion.txt` |
| `references` | Paragraphs of `references.txt` (empty if the file is missing) |
| `works` | One entry per work, with `w.title` and `w.images` |

### Repeating parts

Loop tags go on their own line, and everything between them is repeated:

```
{%p for p in intro %}
{{ p }}
{%p endfor %}

{%p for w in works %}
{%p for img in w.images %}
{{ w.title }}          <- Heading style
{{ img }}
{%p endfor %}
{%p endfor %}

{%p for p in conclusion %}
{{ p }}
{%p endfor %}

{%p if references %}
References            <- Heading style
{%p for r in references %}
{{ r }}
{%p endfor %}
{%p endif %}
```

This is a sketch: your real layout can wrap these tags however you like, 
as long as each tag sits in its own paragraph.

### Tips

- **Type each placeholder in one go.** Word sometimes splits text into pieces
  behind the scenes, and a split placeholder isn't recognized. If one shows
  up unreplaced in the output, delete it and retype it, or paste it as plain
  text.
- **Use a Heading style for work titles** so they appear in the table of
  contents.
- **Force each image onto its own page** with a page break between the loops
  rather than relying on image size. Wide images are short enough for two to
  share a page.
- **Keep your template private.** It might contain personal information.
  Don't commit it to the repository.

### Where the template is found

The first one that exists is used:

1. The path passed with `--template`. If it doesn't exist, the tool stops
   instead of falling back.
2. `template.docx` inside the class folder.
3. `template.docx` in your user config folder. On Windows that is
   `%APPDATA%\pflmake\`. On Linux it's usually `~/.config/pflmake/`. Put your template there once and you never have to
   mention it again.

If none is found, the error lists the places it looked.

## Finishing the document

The tool doesn't update the table of contents, so if your template has one, you need to refresh it yourself. In Word:

1. Right-click the table of contents and choose **Update Field**, then
   **Update entire table**.
2. Check the document.
3. **File → Save As → PDF**, or **Export**.

## Troubleshooting

- **A placeholder shows up as `{{ something }}` in the output:** Word split
  it. Retype it (see Tips).
- **A work is missing:** check the extension is supported and the file is
  directly inside `images/` or one of its subfolders.
- **"No images found" warning:** `images/` has no `.jpg`, `.jpeg` or `.png`
  files. The document is still built, without any works.
- **"Missing 'images' folder":** the class folder needs an `images/` folder.
  Check the path you passed.
- **"Could not find file":** `intro.txt` or `conclusion.txt` is missing from
  the class folder.
- **"No template found":** the error lists every place it looked. Pass one
  with `--template` or put it in one of those places.
- **An image is reported as unrecognized or corrupted:** the file isn't a
  valid image. Replace it or remove it, then run again.
- **The table of contents is empty:** the work titles need a Heading style
  in the template, and the table has to be updated in Word.
- **A portrait photo comes out sideways:** it should be fixed automatically.
  If it isn't, open an issue with the file's details.
- **Saving fails:** close the output DOCX in Word and run again.
- **Accents look wrong in a redirected file (`> out.txt`):** the tool writes
  UTF-8, but PowerShell 5.1 re-encodes redirected output. Use `cmd.exe` or
  PowerShell 7, or run
  `[Console]::OutputEncoding = [System.Text.Encoding]::UTF8` first.

## Development

```
git clone https://github.com/NicoCodesCode/pflmake
cd pflmake
uv sync
uv tool install --editable .
```

The editable install makes the `pflmake` command run your working copy, so
code changes apply immediately. After adding or removing a dependency, or
changing the entry point in `pyproject.toml`, reinstall with
`uv tool install --editable . --force`.

### Project layout

```
src/pflmake/
├── cli.py            # arguments and the main flow
├── errors.py         # PflmakeError, raised for any expected failure
├── console.py        # colored messages (the only place that prints)
├── answers.py        # asks questions, reuses saved answers
├── config.py         # reads and writes config.yaml
├── inputs/           # reading the class folder
│   ├── folder.py     # validates the class folder, loads the text files
│   ├── text.py       # reads paragraphs from text files
│   ├── works.py      # scans the images folder into works
│   ├── images.py     # image detection, rotation fix and sizing
│   └── fs.py         # small filesystem helpers
└── document/         # the Word side
    ├── template.py   # finds and loads the template, lists its placeholders
    └── render.py     # output path and rendering
examples/
└── template-example.docx
```

### How the pieces fit

`main()` in `cli.py` runs these stages in order:

1. Validate the class folder and find the template.
2. Load `intro.txt`, `conclusion.txt` and `references.txt`.
3. Work out which placeholders the template has, and ask for the ones
   without a saved answer (saving them to `config.yaml`).
4. Scan the images into works and size them.
5. Render the template and save the DOCX.

Modules don't exit the program. They raise `PflmakeError` with a message for
the user, and `main()` is the only place that catches it, prints the message
and exits with code 1. Any other exception is a bug and shows a traceback.

Messages for the user go through `console.py` (`error`, `warn`, `info` and
`success`), never through `print` directly. The `input()` prompts are the
only exception.

Imports point one way: `cli.py` imports from everything else, and any module
may import from `errors.py` and `console.py`. Avoid imports between the
`inputs` and `document` packages, so you don't get circular imports.