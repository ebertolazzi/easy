# CTAN submission data — package `easy`, release 6.0

Everything needed to fill in the upload form at <https://ctan.org/upload>.
The archive to upload is produced by `rake ctan`:

    build_ctan/easy.zip      (the directory easy/ only, no TDS archive)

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
| Topics | `collection` (current catalogue entry); plus `maths`, `matrix`, `table`, `biblio` (keys checked in <https://www.ctan.org/json/3.0/topics>) |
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

- Following your feedback on 6.0, the archive no longer contains a TDS
  archive, and the manuals are renamed `<package>-doc.pdf`
  (`docmat.pdf` -> `easymat-doc.pdf`, and so on); the old `doc*.pdf`
  files in the CTAN directory can be removed.

The archive contains only the directory `easy/`. The PDF
manuals `easy/easy_doc/<package>/<package>-doc.pdf` are built from the
sources in the same directories with `latexmk -cd -r easy_doc/latexmkrc
easy_doc/<package>/<package>-doc.tex` (pdfLaTeX). The file `LICENSE` is the text of
LPPL 1.3c; every `.sty` file carries the LPPL notice.

---

## Contents of the archive

| In `easy/` | Content |
|---|---|
| `README.md`, `LICENSE`, `CHANGELOG.md`, `easy.png` | documentation, license |
| `tex/easy.sty`, `easyeqn.sty`, `easymat.sty`, `easybmat.sty`, `easytable.sty`, `easyvector.sty`, `easybib.sty` | the packages |
| `easy_doc/<package>/<package>-doc.pdf` (6 manuals) | PDF manuals |
| `easy_doc/<package>/<package>-doc.tex`, `examples/*.tex`, `common/easydoc.sty`, `latexmkrc` | sources of the manuals |

No `easy.tds.zip`: CTAN installs TDS archives only when a distribution
asks for them (CTAN feedback on 6.0, 2026-12-28).

## Checks done by `rake ctan`

- the regression tests (`rake test`) pass and the six manuals are rebuilt
  (`rake pdf`);
- the rules of <https://ctan.org/help/upload-pkg> and of the CTAN upload
  addendum: no hidden, auxiliary, empty or symlinked files; names without
  spaces or special characters and distinct after lowercasing; text files
  in UTF-8 without BOM and with LF line endings; no `tex-archive` URLs;
- the version is the same in `README.md` (Release), in the first section
  of `CHANGELOG.md` (no "Unreleased" section), in this file, and the dates
  match the `\ProvidesPackage` lines (all equal);
- files have mode 0644 and directories 0755; the zip carries no extra
  attributes (`zip -X`), so no `__MACOSX` or `.DS_Store` entries.

## Release checklist

1. Update `Release` in `README.md`, the `\ProvidesPackage` dates and
   versions, `CHANGELOG.md` and the version in this file.
2. `rake ctan`, then inspect `unzip -l build_ctan/easy.zip`.
3. `rake doc_install`, `rake validation`, commit, tag (`git tag 6.0`) and
   push, so that the home page and the repository match the upload.
4. `rake upload_to_ctan`, or upload `build_ctan/easy.zip` at
   <https://ctan.org/upload> with the data above.

## Upload from the command line

The Rakefile uses the CTAN submission API (<https://ctan.org/help/submit>)
with the fields of this file (summary, description, announcement and notes
are read from the sections above):

- `rake validation`: tests, manuals and CTAN rules, to run before a
  commit; `ONLINE=yes rake validation` also builds the zip and validates it
  at CTAN (nothing is uploaded);
- `rake ctan_validate`: validate `build_ctan/easy.zip` at CTAN;
- `rake upload_to_ctan`: does nothing if this release is already on CTAN
  (<https://www.ctan.org/json/3.0/pkg/easy>) or was already uploaded from
  here (stamp file `ctan/UPLOADED`, to commit after the upload); otherwise
  validates, asks for confirmation (`CONFIRM=yes` to skip the question) and
  uploads.
