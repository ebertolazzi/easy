# The EASY macros family

Release 6.0 (December 2026)

<p align="center"><img src="./easy.png" alt="EASY macros" width="260"></p>

A family of LaTeX packages for equations with array-like alignment, block
matrices and tables with rules, vectors with a C-like index syntax and
custom bibliographies.

- **Online documentation**: <https://ebertolazzi.github.io/easy/>
  (sources in `doc_generate/`, built with `rake doc`)
- **PDF manuals**: in `easy_doc/<package>/` (links below)

## Installation

Copy the files of `tex/` where TeX looks for inputs, for example
`~/Library/texmf/tex/latex/easy/` (macOS) or `~/texmf/tex/latex/easy/`
(Linux), or keep them next to your document. The packages need LaTeX
2020-10 or later and work with pdfLaTeX, LuaLaTeX and XeLaTeX.

## The packages

### easyeqn

Equation environments **EQ** and **EQA** that replace `equation` and
`eqnarray` and accept an `array`-like column specification. The label field
is fully customizable. With the default behaviour only the equations that
are labelled *and referenced* get a number (option `allnumber` numbers all
of them); option `warning` reports the labels that are never referenced.
Option `math` adds macros for fractions, partial and total derivatives,
sums, boxed formulas and vector operators. EQ and EQA can be mixed with the
standard environments and work together with `amsmath` and `hyperref`.

[PDF manual](easy_doc/easyeqn/easyeqn-doc.pdf)

### easymat, easybmat, easytable

Block matrices (`easymat`, `easybmat`) and tables (`easytable`):

- the macros are reentrant: block matrices can have block matrices as
  entries, up to 8 levels;
- row heights and column widths can be made equal, and a minimum size can
  be given for cells or for the whole matrix (or table);
- many kinds of rules between rows and columns (solid of various
  thicknesses, dashed, dotted, dot-dash);
- paths of rules drawn from inside a block matrix or table with a
  *turtle graphics* syntax (`\addpath`), useful for difficult splittings,
  for example to describe Gaussian elimination.

[PDF manual of easymat](easy_doc/easymat/easymat-doc.pdf) ·
[PDF manual of easybmat](easy_doc/easybmat/easybmat-doc.pdf) ·
[PDF manual of easytable](easy_doc/easytable/easytable-doc.pdf)

### easyvector

A **C**-like syntax for the components of vectors and matrices: after
`\newvector(x)[xv]`, `\xv` is the bold vector **x** and `\xv[i,j]` its
component x<sub>i,j</sub> (`;` starts the superscripts: `\xv[i;k]` →
x<sub>i</sub><sup>k</sup>).

[PDF manual](easy_doc/easyvector/easyvector-doc.pdf)

### easybib

A simple syntax for writing custom bibliographies, emulating and extending
the bibliography style of *AMS-TeX*; the format of the references is easy to
customize.

[PDF manual](easy_doc/easybib/easybib-doc.pdf)

> **Note**: for new documents BibTeX or biblatex are the better choice.

## Repository layout

| Path | Content |
|---|---|
| `tex/` | the packages: `easy.sty` (common internals, loaded by the others), `easyeqn.sty`, `easymat.sty`, `easybmat.sty`, `easytable.sty`, `easyvector.sty`, `easybib.sty` |
| `easy_doc/` | LaTeX manuals: `<package>/<package>-doc.tex`, their examples in `<package>/examples/`, the shared layout `common/easydoc.sty`, `latexmkrc` |
| `doc_generate/` | sources of the online documentation (Sphinx), see `doc_generate/README-DOC.md` (GitHub repository only) |
| `docs/` | the published web site (GitHub Pages), written by `rake doc_install` (GitHub repository only) |
| `tests/` | regression tests (`tests/run.sh`, GitHub repository only) |
| `legacy/` | latex2html bindings and old files, no longer used (GitHub repository only) |

## Building

```bash
rake pdf          # PDF manuals (latexmk)
rake test         # regression tests (ENGINE=lualatex rake test for LuaLaTeX)
rake doc          # online documentation in doc_generate/build/html
rake doc_install  # ... and copy it into docs/
rake ctan         # CTAN upload archive in build_ctan/ (see ctan/SUBMISSION.md)
rake clean        # remove the LaTeX auxiliary files
```

Without rake, a single manual is built with
`latexmk -cd -r easy_doc/latexmkrc easy_doc/easyeqn/easyeqn-doc.tex`.

## License

Copyright (C) 1996–2026 Enrico Bertolazzi, University of Trento.

This work may be distributed and/or modified under the conditions of the
[LaTeX Project Public License](https://www.latex-project.org/lppl/), either
version 1.3c of this license or (at your option) any later version; the
text of the license is in the file `LICENSE`. This work has the LPPL
maintenance status "maintained"; the current maintainer is Enrico
Bertolazzi (enrico.bertolazzi@unitn.it). The work consists of the files
`tex/*.sty` and the manuals in `easy_doc/`. See [CHANGELOG.md](CHANGELOG.md) for the history of
the changes.
