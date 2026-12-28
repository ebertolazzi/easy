# easymat

`easymat` (v0.6, 2026/12/26) provides the math environment `MAT`, a
re-implementation of `array` for block matrices. Columns, rows or both can
be balanced to equal sizes; rules of several kinds (solid of ten
thicknesses, dashed, dotted, dot-dash) go between columns, as declared in
the preamble, and between rows, as given right after `\\`. Paths of rules
can be drawn through the cells, and `MAT` environments can be nested.
For the same environment with the row rules declared in a second preamble
see [easybmat](easybmat.md).

{download}`PDF manual </_generated/pdf/easymat-doc.pdf>`

## Loading

```latex
\usepackage[thinlines]{easymat}   % or [thicklines]
```

| Option       | Meaning |
|--------------|---------|
| `thinlines`  | Thinner rules: solid `0.7pt`, dashed/dotted `0.5pt`. |
| `thicklines` | Thicker rules: solid `1.5pt`, dashed/dotted `1.2pt`. |

Without options solid rules are `1pt` and dashed/dotted rules `0.7pt`
thick.

## The `MAT` environment

```latex
\begin{MAT}(eq,mx,my)[ex,MX,MY]{cols}
  a & b & ... & n \\<rule>
  ...
\end{MAT}
```

All the arguments but `{cols}` are optional; `(eq)` and `[ex]` may be
given alone. `MAT` is used in math mode and is vertically centred.

`(eq,mx,my)`
: `eq` selects the balancing (table below, default `@`); `mx` and `my`
  are the minimum width and height of every cell, for example `20pt`.

`[ex,MX,MY]`
: `ex` is the extra space around each entry (default `2pt`); `MX` and
  `MY` are the minimum total width and height of the whole matrix, for
  example `3cm` (`0pt` means no minimum).

`{cols}`
: One letter per column, `l`, `c` or `r`, with an optional rule code
  before, between and after the letters.

| `eq` | Effect |
|------|--------|
| `@`  | no balancing |
| `r`  | all rows have the same height |
| `c`  | all columns have the same width |
| `b`  | equal row heights and equal column widths |
| `e`  | every cell is a square: rows and columns all have the same size |

### Rule codes

The same codes are used in the column preamble, after `\\`, in `\first`
and in `\addpath`:

```{list-table}
:header-rows: 1

* - Code
  - Rule
* - nothing (or `@` in the preamble)
  - no rule
* - `|`
  - solid (in rows also `-`)
* - `:`
  - dashed
* - `;`
  - dot-dash
* - `.`
  - dotted
* - `0` `1` `2` `3`
  - solid, 1/5, 1/4, 1/3, 1/2 of the normal thickness
* - `4`
  - solid, normal thickness (same as `|`)
* - `5` `6` `7` `8` `9`
  - solid, 2, 3, 4, 5, 6 times the normal thickness
```

`\easydashlen{dim}` and `\easydashsep{dim}` set the length of the dashes
(default `5pt`) and the gap between dashes and dots (default `2pt`).

### Commands inside `MAT`

`\\<rule>`
: Ends a row; the rule code written immediately after `\\` is drawn
  below the row. **Every row, the last one included, must end with
  `\\`.**

`\first<rule>`
: The rule above the first row, for example `\first-`.

`\aligntop`, `\alignbottom`
: Align the entries of the current row at the top or at the bottom of
  the row (the default is centred).

`\addpath{(x,y,rule)moves}`
: Draws a path of rules through the cell corners. `(x,y)` is the
  starting corner, with `(0,0)` the bottom-left corner of the matrix;
  `rule` is a rule code; `moves` is a string of `l`, `r`, `u`, `d`, each
  drawing one cell side to the left, right, up or down. The `\addpath`
  commands must be written **before the last `\\`**.

`MAT` can be nested inside a cell up to 8 levels deep. There is no limit on
the number of rows and columns.

## Examples

### Rules and row alignment

```{easyexample} easymat/docmat.1
`\first` draws the top rule, the codes after `\\` the row rules.
```

### Nesting

```{easyexample} easymat/docmat.2
```

### Balancing

```{easyexample} easymat/docmat.3
No balancing, equal row heights `(r)`, equal column widths `(c)`.
```

```{easyexample} easymat/docmat.4
Both `(b)`, and square cells `(e)`.
```

### Minimum sizes

The minimum size of each cell:

```{easyexample} easymat/docmat.5
```

The minimum size of the whole matrix:

```{easyexample} easymat/docmat.6
```

### Rule thicknesses

```{easyexample} easymat/docmat.7
The codes `0` to `9`.
```

### Paths

```{easyexample} easymat/docmat.8
```

```{easyexample} easymat/docmat.9
```

### A recursive matrix

Nested `MAT` environments built by a recursive macro (it takes a while to
typeset):

```{easyexample} easymat/docmat.10
```
