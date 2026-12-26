# CTAN submission data — package `easy`, release 6.0

Everything needed to fill in the upload form at <https://ctan.org/upload>.
The archive to upload is produced by `rake ctan`:

    build_ctan/easy.zip      (easy/ + easy.tds.zip)

Before uploading, check the points marked **[verify]**.

---

## Form fields

| Field | Value |
|---|---|
| Name of your contribution | `easy` |
| Version | `6.0 2026-12-26` |
| Author | Enrico Bertolazzi |
| Uploader name | Enrico Bertolazzi |
| Uploader email | enrico.bertolazzi@unitn.it |
| Update or new package | **Update** of the existing CTAN package `easy` (<https://ctan.org/pkg/easy>; in TeX Live as `easy`, collection-latexextra, catalogue version 0.99, license `lppl1`) |
| Suggested CTAN directory | `/macros/latex/contrib/easy` (the current one **[verify]** on the package page) |
| License | LaTeX Project Public License 1.3c (`lppl1.3c`) |
| Home page | <https://ebertolazzi.github.io/easy/> **[verify]** published (`rake doc_install`, then push and enable GitHub Pages on `docs/`) |
| Bug tracker | <https://github.com/ebertolazzi/easy/issues> |
| Repository | <https://github.com/ebertolazzi/easy> |
| Support | mailto:enrico.bertolazzi@unitn.it |
| Topics | `collection` (current catalogue entry); suggested additions `maths`, `matrix`, `table`, `bibliography` **[verify]** the keys in the topic list of the form |
| File | `build_ctan/easy.zip` |

### Summary (one line)

Equations with array-like alignment, block matrices, tables, vectors and bibliographies.

### Description

The bundle `easy` collects several LaTeX packages that simplify common
typesetting tasks in mathematical documents:

- `easyeqn` provides the equation environments `EQ` and `EQA`, with an
  array-like column specification, fully customizable labels, the option to
  number only the equations that are labelled and referenced, and macros
  for partial and total derivatives (in fraction or inline form), sums,
  products and boxed formulas. It works together with `amsmath`, `hyperref`
  and `showkeys`.
- `easymat` and `easybmat` typeset block matrices with equal row heights or
  column widths, minimum cell sizes, many kinds of rules (solid of several
  thicknesses, dashed, dotted, dot-dash) and paths of rules drawn with a
  turtle-graphics syntax; block matrices can be nested.
- `easytable` applies the same machinery to tables.
- `easyvector` gives a C-like syntax for the components of vectors and
  matrices: `\x[i,j]` for x with indices i, j.
- `easybib` writes bibliographies in the style of AMS-TeX with
  customizable formats.
- `easy.sty` holds the internals shared by the other packages.

Each package has a PDF manual with many examples; an online version of the
documentation is at <https://ebertolazzi.github.io/easy/>.

### Announcement (sent to the ctan-ann list)

Release 6.0 of the `easy` bundle modernizes all the packages (LaTeX
2020-10 or later, LPPL 1.3c) and fixes several long-standing problems:
`easyeqn` works again with current `hyperref`, `\eqref` survives `amsmath`
loaded afterwards, `\tfrac`/`\dfrac` are correct, option `allnumber`
numbers every equation and the new `\easytotderinline` gives an inline
total derivative; block matrices and tables are no longer limited to 30
rows or columns; `easyvector` and `easybib` fix the saved copies of the
redefined commands and `\refname`. The manuals have been revised and
extended, and the documentation is also online.

### Notes to the CTAN team

This is an update of `easy` (catalogue version 0.99). Please note:

- **License change**: from LPPL 1 (`lppl1`) to **LPPL 1.3c** (`lppl1.3c`);
  all files now carry the LPPL 1.3c notice and `LICENSE` is its text.
- **Version**: the bundle is numbered by release (`6.0`); the packages
  carry their own versions in `\ProvidesPackage` (easy v2.3, easyeqn v2.0,
  easymat v0.6, easybmat v1.2, easytable v1.3, easyvector v1.1,
  easybib v0.8), all dated 2026/12/26.
- The summary can stay "A collection of easy-to-use macros" if you prefer
  the current one.

The archive contains the directory `easy/` and a TDS archive `easy.tds.zip`
(`tex/latex/easy`, `doc/latex/easy`, `source/latex/easy`). The PDF
manuals in `easy/easy_doc/<package>/` are built from the sources in the
same directories with `latexmk -cd -r easy_doc/latexmkrc
easy_doc/<package>/doc*.tex` (pdfLaTeX). The file `LICENSE` is the text of
LPPL 1.3c; every `.sty` file carries the LPPL notice.

---

## Contents of the archive

| In `easy/` | TDS location |
|---|---|
| `README.md`, `LICENSE`, `CHANGELOG.md`, `easy.png` | `doc/latex/easy/` |
| `tex/easy.sty`, `easyeqn.sty`, `easymat.sty`, `easybmat.sty`, `easytable.sty`, `easyvector.sty`, `easybib.sty` | `tex/latex/easy/` |
| `easy_doc/<package>/doc*.pdf` (6 manuals) | `doc/latex/easy/` |
| `easy_doc/<package>/doc*.tex`, `examples/*.tex`, `common/easydoc.sty`, `latexmkrc` | `source/latex/easy/` |

## Checks done by `rake ctan`

- the regression tests (`rake test`) pass and the six manuals are rebuilt
  (`rake pdf`);
- every file exists, names have no spaces and no hidden files are included;
- all `\ProvidesPackage` lines carry the same release date;
- each PDF manual is newer than its sources and the `.sty` files;
- files have mode 0644 and directories 0755; the zip carries no extra
  attributes (`zip -X`), so no `__MACOSX` or `.DS_Store` entries.

## Release checklist

1. Update `Release` in `README.md`, the `\ProvidesPackage` dates and
   versions, `CHANGELOG.md` and the version in this file.
2. `rake ctan`, then inspect `unzip -l build_ctan/easy.zip`.
3. `rake doc_install`, commit, tag (`git tag v6.0`) and push, so that the
   home page and the repository match the upload.
4. Upload `build_ctan/easy.zip` at <https://ctan.org/upload> with the data
   above.

## Optional: upload from the command line

The CTAN submission API accepts the same fields
(<https://ctan.org/help/submit>). Validate first, then upload:

```bash
curl https://ctan.org/submit/validate \
  --form-string pkg=easy \
  --form-string version="6.0 2026-12-26" \
  --form-string author="Enrico Bertolazzi" \
  --form-string uploader="Enrico Bertolazzi" \
  --form-string email=enrico.bertolazzi@unitn.it \
  --form-string update=true \
  --form-string ctanPath=/macros/latex/contrib/easy \
  --form-string license=lppl1.3c \
  --form-string home=https://ebertolazzi.github.io/easy/ \
  --form-string bugtracker=https://github.com/ebertolazzi/easy/issues \
  --form-string repository=https://github.com/ebertolazzi/easy \
  --form-string support=mailto:enrico.bertolazzi@unitn.it \
  --form-string topic=maths --form-string topic=matrix \
  --form-string topic=table --form-string topic=bibliography \
  --form-string summary="Equations with array-like alignment, block matrices, tables, vectors and bibliographies." \
  --form-string description="$(sed -n '/^### Description/,/^### Announcement/p' ctan/SUBMISSION.md | sed '1d;$d')" \
  --form-string announcement="$(sed -n '/^### Announcement/,/^### Notes/p' ctan/SUBMISSION.md | sed '1d;$d')" \
  -F file=@build_ctan/easy.zip
# same command with https://ctan.org/submit/upload to submit
```

**[verify]** the field names on <https://ctan.org/help/submit> before using
the command line: the web form is the reference.
