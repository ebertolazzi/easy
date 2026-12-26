# EASY macros

```{image} _static/logo.png
:alt: EASY macros
:class: easy-logo
:align: center
```

<p class="easy-tagline">
A family of LaTeX packages for equations with array-like alignment, block
matrices and tables with rules, vectors with a C-like index syntax and
custom bibliographies.
</p>

```latex
\usepackage[math]{easyeqn}   % equations: EQ, EQA, numbering of referenced equations
\usepackage{easymat}         % block matrices, rules given row by row
\usepackage{easybmat}        % block matrices, rules given by row/column patterns
\usepackage{easytable}       % tables with equal rows/columns and rules
\usepackage{easyvector}      % \newvector: x[i,j] -> x_{i,j}
\usepackage{easybib}         % AMS-TeX like bibliographies
```

## The packages

::::{grid} 1 2 3 3
:gutter: 3

:::{grid-item-card} easyeqn
:link: easyeqn
:link-type: doc

Equation environments `EQ` and `EQA` with an array-like column
specification; numbering of the referenced equations only; custom labels;
macros for derivatives, sums and boxes.
:::

:::{grid-item-card} easymat
:link: easymat
:link-type: doc

Block matrices with equal column widths or row heights, rules between rows
given after `\\`, paths of rules drawn with a turtle-graphics syntax.
:::

:::{grid-item-card} easybmat
:link: easybmat
:link-type: doc

Block matrices whose row and column rules are both given in the
preamble, nestable up to 8 levels.
:::

:::{grid-item-card} easytable
:link: easytable
:link-type: doc

Tables in text mode with the same rule and balancing machinery of
`easybmat`.
:::

:::{grid-item-card} easyvector
:link: easyvector
:link-type: doc

A C-like syntax for the components of vectors and matrices:
`\x[i,j]`, `\A[i;k]`, bold vector names.
:::

:::{grid-item-card} easybib
:link: easybib
:link-type: doc

Bibliography entries in the style of AMS-TeX (`\paperref`, `\bookref`)
with customizable formats.
:::

::::

## Installation

Copy the files of `tex/` where TeX looks for inputs, for example
`~/Library/texmf/tex/latex/easy/` (macOS) or `~/texmf/tex/latex/easy/`
(Linux), or keep them next to your document. The packages need LaTeX
2020-10 or later and work with pdfLaTeX, LuaLaTeX and XeLaTeX.

The PDF manuals are in the page of each package. The sources are on
[GitHub](https://github.com/ebertolazzi/easy).

```{toctree}
:hidden:
:maxdepth: 2

easyeqn
easymat
easybmat
easytable
easyvector
easybib
compatibility
License <LICENSE>
```
