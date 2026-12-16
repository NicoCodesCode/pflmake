# pflmake

Build a portfolio document (DOCX) from a template and a folder of images.

Made for university coursework portfolios, but nothing in it is specific to
universities: your layout, logos and fixed text live in your own template,
and any placeholder you add to it becomes a question the tool asks.

## How it works

You don't need to know how to program to use `pflmake`, but you do need a
Word template, and that's the part that takes a little learning.

1. A **template** is a normal Word document where the parts that change
   (course name, your pictures, your introduction) are replaced by short
   placeholders in curly braces, like `{{ course }}`.
2. For each portfolio, you make a **folder** with your images and a few text
   files.
3. You run `pflmake` on that folder. It asks you what to put in the placeholders it doesn't know
   yet (like the course name), and remembers your answers.
4. It fills in the template and saves a finished `.docx` in the folder's
   `output/` directory.
5. You open the DOCX, update the table of contents if necessary, and export the PDF.

The placeholders in curly braces come from [Jinja2](https://jinja.palletsprojects.com/),
a templating language that [docxtpl](https://docxtpl.readthedocs.io/) uses
to fill in Word files. You don't need to learn all of it. This README explains
the few things you need.

## Requirements

- [uv](https://docs.astral.sh/uv/)
- Microsoft Word, or any program that can edit and export a DOCX
- A template (you can start from the included example)

## Install

```
uv tool install pflmake
```

After this, `pflmake` works from any folder. To update later, run
`uv tool upgrade pflmake`.

If uv warns that its `bin` folder is not on your PATH, run
`uv tool update-shell` once and open a new terminal.

To try it without installing, run it once with `uvx`:

```
uvx pflmake "C:\uni\physics 2"
```

To get the latest unreleased code instead of the published version, install
from GitHub:

```
uv tool install git+https://github.com/NicoCodesCode/pflmake
```

## Quick start

The fastest way to see how it works is to use the example template.

**1. Install the tool** (see "Install" above).

**2. Make a class folder** with these files:

```
my class/              <- you can name it anything you want
├── template.docx      <- a copy of examples/template-example.docx
├── intro.txt          <- a few paragraphs, any text
├── conclusion.txt     <- a few paragraphs, any text
└── images/
    ├── 01_First_Work.jpg
    └── 02_Second_Work.png
```

**3. Run it:**

```
pflmake "C:\path\to\my class"
```

**4. Answer the questions.** The example template asks for a course,
a professor and a date.

**5. Open the result** in `my class\output\`. Word will probably ask whether
to update the fields in the document. Click **Yes**, and the table of
contents fills in by itself (see "Finishing the document"). Then export the
PDF if you need one.

Once that works, open `template.docx` in Word and change it into your own
layout (see "Your template" below).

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

## Your portfolio folder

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

A template is a Word document you design yourself. Everything that stays
the same in every portfolio (your name, university, logo, fonts, headers)
is typed normally. Everything that changes is written as a `{{ placeholder }}` in curly
braces and it gets replaced by a value. There are a few other special lines that repeat or hide parts
of the document. Each step below introduces them when you need them.

**The easiest way to start is to copy [template-example.docx](https://github.com/NicoCodesCode/pflmake/blob/main/examples/template-example.docx) and
edit it**, instead of building one from scratch.


### Step 1: the cover

Type your fixed text normally, and write a placeholder wherever something changes:

```
Your University
Course: {{ course }}
Professor: {{ professor }}
Date: {{ date }}
```

A few rules for placeholders:

- You choose the names. Use letters, numbers and underscores, and don't
  start with a number. No spaces or hyphens (`{{ semester_name }}` works,
  `{{ semester-name }}` doesn't).
- A placeholder can sit anywhere in a paragraph, mixed with normal text:
  `Course: {{ course }}`.
- For every placeholder, the tool asks what to put in its place the first
  time you run it, and saves your answer in `config.yaml` inside the class
  folder. If you add another one later, like `{{ semester }}`, it starts
  asking for that too, with no changes to the tool.

### Step 2: the introduction and conclusion

The cover has one value per placeholder, but an introduction can have any
number of paragraphs, so the template can't know how many placeholders to
include. A **loop** solves that: it repeats part of the template once for
each item. Read this one as "for each paragraph in the introduction, write
it":

```
{%p for p in intro %}
{{ p }}
{%p endfor %}
```

Each of these three lines goes in its own paragraph. The first and last
start and end the loop, and they disappear when the tool saves the
portfolio. The middle one is repeated once for each paragraph in
`intro.txt`, keeping the formatting you gave it (font, spacing,
justification). `p` is just a name for "the current paragraph". If you
rename it, rename it in both places.

Rules for the loop lines (the ones starting with `{%p`):

- Each one must be **alone in its own paragraph**, with no other text.
  Anything next to it is removed along with it.
- The `p` in `{%p` means the whole paragraph is repeated or removed, not
  just a piece of text.
- Tip: press the **¶** button (Home tab) to show paragraph marks, which
  makes it easy to see which paragraph each line is in.

The paragraphs come from `intro.txt`. The conclusion works the same way,
with `conclusion` and `conclusion.txt`:

```
{%p for p in conclusion %}
{{ p }}
{%p endfor %}
```

Put your heading ("Introduction", "Conclusion") **before** the loop, as
normal text with a Heading style.

### Step 3: the works (your images)

The same rules as in Step 2 apply to every `{%p ... %}` line below. 
Each work has a title and one or more images, so there are two loops, 
one inside the other, and a **condition** `if` that only includes its content when something is true:

```
{%p for w in works %}                 <- starts the loop over works
{{ w.title }}                         <- the work's title with Heading style
{%p for img in w.images %}            <- starts the loop over that work's images
{%p if not loop.first %}              <- "only from the second image on..."
[a paragraph containing only a page break]
{%p endif %}
{{ img }}                             <- the picture itself
{%p endfor %}                         <- ends the images loop
{%p endfor %}                         <- ends the works loop
```

What each part means:

- `w.title` is the title, made from the image's file name or the subfolder's name. `01_Free_Fall.jpg`
  becomes "Free Fall".
- `{{ img }}` inserts the picture. Put it alone in a paragraph, which you can
  center or align however you like.
- The condition `if not loop.first` means 'from the second image on'. 
  This block adds a page break between the images of the same work, 
  so each image gets its own page. The page break paragraph is
  made with **Ctrl+Enter** and must contain nothing else. A work with one
  image never gets the break.
- Give the `{{ w.title }}` paragraph a **Heading** style (Heading 1, for
  example). That's what puts each work in the table of contents.

If your layout happens to put the title and image inside a table, put the loop lines
**outside** the table, in the paragraphs before and after it. The whole
table then repeats for each image. Page breaks must also stay outside the
table, because a break inside a cell pushes the whole table to the next page.

### Step 4: the references (optional)

If your folder has a `references.txt` file, a "References" page appears.
Without it, the whole page disappears, including its heading:

```
{%p if references %}
References                            <- Heading style
{%p for r in references %}
{{ r }}
{%p endfor %}
{%p endif %}
```

`if` means "only include everything up to `endif` when there are
references". This is a condition, like the one in Step 3. For APA 7 style, 
give the `{{ r }}` paragraph a hanging indent (Paragraph settings, Special, Hanging).

### Step 5: the table of contents

Insert a normal Word table of contents (References tab, Table of
Contents). It lists everything that uses a Heading style. The tool can't
fill in the page numbers, so you have to update the table after the
document is generated. See "Finishing the document" below.

### The names the tool fills in for you

These four names are reserved: the tool fills them from your class folder
and never asks about them.

| Name | Filled in from |
| --- | --- |
| `intro` | The paragraphs of `intro.txt` |
| `conclusion` | The paragraphs of `conclusion.txt` |
| `references` | The paragraphs of `references.txt` (empty if the file is missing) |
| `works` | One entry per work, with `w.title` and `w.images` |

Any other `{{ placeholder }}` you write becomes a question.

Names inside a loop like p, w, img and r only exist inside their loop, 
so the tool never asks about them.

### Common mistakes

- **The tool stops with "The template has a mistake":** a loop or condition
  is not closed properly, or a placeholder is malformed. The message includes
  the reason, followed by a checklist. Check that:
  - Every `for` has exactly one `endfor`, and every `if` has exactly one
    `endif`. A missing or an extra one causes this error.
  - Each of those lines sits alone in its own paragraph.
  - Every placeholder has both `{{` and `}}`.

  The message doesn't give a line number, because the position Jinja reports
  doesn't match anything you can see in Word. Use the ¶ button to check each
  line, and compare with [template-example.docx](https://github.com/NicoCodesCode/pflmake/blob/main/examples/template-example.docx).
- **Text next to a loop or condition line disappears:** the whole paragraph
  is removed, including that text, and the tool doesn't report an error.
  Keep each of those lines alone in its paragraph.
- **A placeholder shows up unchanged in the output (`{{ course }}`):** this
  is rare, but Word can split text into hidden pieces after spell-check,
  autocorrect or a formatting change, and then the placeholder isn't
  recognized. Delete it and type it again in one go, or paste it as plain
  text (**Ctrl+Shift+V**).
- **Work titles missing from the table of contents:** the title paragraph
  needs a Heading style, and the table has to be updated in Word.
- **Two images on one page:** make sure the page break paragraph is inside
  the `if not loop.first` condition and outside any table.
- **Keep your template private.** It usually has your name and logo, so
  don't commit it to a public repository.

### Where the template is found

The first one that exists is used:

1. The path passed with `--template`. If it doesn't exist, the tool stops
   instead of trying the others.
2. `template.docx` inside the class folder.
3. `template.docx` in your user config folder. On Windows that is
   `%APPDATA%\pflmake\`, and on Linux it's usually `~/.config/pflmake/`.
   Put your template there once and you never have to mention it again.

If none is found, the error lists the places it looked.

## Finishing the document

The tool can't calculate page numbers, so the table of contents in a
generated DOCX has to be updated in Word.

**If Word asks to update the fields when you open the file,** click
**Yes**. This is expected, and it updates the table of contents for you. The
prompt appears because [template-example.docx](https://github.com/NicoCodesCode/pflmake/blob/main/examples/template-example.docx) is set to refresh
its fields on open, and documents generated from it keep that setting. Word
words the question as a general warning about fields that may refer to other
files, but the document only refreshes its own table of contents.

**If Word doesn't ask** (for example, if you built your own template from
scratch), update the table yourself:

1. Right-click the table of contents and choose **Update Field**, then
   **Update entire table**.
2. Check the document.
3. **File → Save As → PDF**, or **Export**.

Always check the table of contents before exporting the PDF. If the page
numbers look wrong after the first update, update it a second time, since
the table itself can change the page count.

## Troubleshooting

- **A placeholder shows up as `{{ something }}` in the output:** Word split
  it. Retype it.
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
- **"The template has a mistake":** see "Common mistakes" in the template
  guide. It's almost always a missing or extra `endfor` or `endif`.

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

The editable install and the one from PyPI share the same command name, so
installing one replaces the other. To switch back to the published version,
run `uv tool install pflmake --force`. To return to development mode, run
`uv tool install --editable . --force` again from the project folder.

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