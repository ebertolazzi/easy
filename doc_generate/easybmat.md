# easybmat

`easybmat` (v1.2, 2026/12/26) provides the math environment `BMAT` for
block matrices. It works like [easymat](easymat.md), with one difference:
both the column rules and alignments **and** the row rules and alignments
are declared in the preamble, so the body is written as a plain
`array`, with `&` and `\\` only. Rows and columns can be balanced to equal
sizes, paths of rules can be drawn through the cells, and `BMAT`
environments can be nested.

{download}`PDF manual </_generated/pdf/easybmat-doc.pdf>`

## Loading

```latex
\usepackage[thinlines]{easybmat}   % or [thicklines]
```

| Option       | Meaning |
|--------------|---------|
| `thinlines`  | Thinner rules: solid `0.7pt`, dashed/dotted `0.5pt`. |
| `thicklines` | Thicker rules: solid `1.5pt`, dashed/dotted `1.2pt`. |

Without options solid rules are `1pt` and dashed/dotted rules `0.7pt`
thick.

## The `BMAT` environment

```latex
\begin{BMAT}(eq,mx,my)[ex,MX,MY]{cols}{rows}
  a & b & ... & n \\
  ...
\end{BMAT}
```

`{cols}` and `{rows}` are required, the other arguments are optional;
`(eq)` and `[ex]` may be given alone. `BMAT` is used in math mode and is
vertically centred.

`(eq,mx,my)`
: `eq` selects the balancing (default `@`, see the table); `mx` and `my`
  are the minimum width and height of every cell.

`[ex,MX,MY]`
: `ex` is the extra space around each entry (default `2pt`); `MX` and `MY`
  are the minimum total width and height of the matrix (`0pt` means no
  minimum).

`{cols}`
: One letter per column, `l` (flush left), `c` (centred), `r` (flush
  right), with optional rule codes before, between and after them.

`{rows}`
: One letter per row, `t` (top), `c` (centred), `b` (bottom), with
  optional rule codes before, between and after them.

| `eq` | Effect |
|------|--------|
| `@`  | no balancing |
| `r`  | all rows have the same height |
| `c`  | all columns have the same width |
| `b`  | equal row heights and equal column widths |
| `e`  | every cell is a square: rows and columns all have the same size |

### Rule codes

```{list-table}
:header-rows: 1

* - Code
  - Rule
* - nothing or `@`
  - no rule
* - `|`
  - solid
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

### Paths

```latex
\addpath{(x,y,rule)moves}
```

Draws a path of rules through the cell corners. `(x,y)` is the starting
corner, with `(0,0)` the bottom-left corner of the matrix; `rule` is a
rule code; `moves` is a string of `l`, `r`, `u`, `d`, each drawing one
cell side to the left, right, up or down. Write the `\addpath` commands
in the last row, after its last entry.

`BMAT` can be nested inside a cell up to 8 levels deep. There is no limit
on the number of rows and columns.

## Examples

### Rules and alignments

```{easyexample} easybmat/docbmat.4
Column alignments and rules in the first preamble, row alignments and rules in the second.
```

### Nesting

```{easyexample} easybmat/docbmat.5
```

### Balancing

```{easyexample} easybmat/docbmat.6
No balancing, equal row heights `(r)`, equal column widths `(c)`.
```

### Minimum sizes

The minimum size of each cell:

```{easyexample} easybmat/docbmat.7
```

The minimum size of the whole matrix:

```{easyexample} easybmat/docbmat.8
```

### Rule thicknesses

```{easyexample} easybmat/docbmat.9
The codes `0` to `9` for both columns and rows.
```

### Paths

```{easyexample} easybmat/docbmat.11
```

```{easyexample} easybmat/docbmat.12
```

### A recursive matrix

Nested `BMAT` environments built by a recursive macro (it takes a while to
typeset):

```{easyexample} easybmat/docbmat.13
```
