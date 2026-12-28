# easyeqn

`easyeqn` (v2.0, 2026/12/26) provides the equation environments `EQ` and
`EQA`. Their columns are declared with an `array`-like specification
(`l`, `r`, `c`), and the equation number can be replaced by any custom
label. By default only the equations that are labelled **and** referenced
get a number, so equations you never cite stay unnumbered. The option
`math` adds macros for fractions, boxes, norms, partial and total
derivatives, sums and products, and small arrays.

{download}`PDF manual </_generated/pdf/easyeqn-doc.pdf>`

## Loading

```latex
\usepackage[allnumber,warning,fleqn,leqno,math]{easyeqn}
```

| Option      | Meaning |
|-------------|---------|
| `allnumber` | Number every `EQ` and every row of `EQA`. Without it only the labelled *and* referenced equations, and those marked with `\yesnumber`, are numbered. With it a label that is never referenced still gets a number. |
| `warning`   | At the end of the run, warn about each label that may not be referenced (with file name and line). For correct file names write `\input{file}` with braces. |
| `fleqn`     | Set the equations flush left (same as `\equationleft`). |
| `leqno`     | Put the equation numbers on the left. |
| `math`      | Define the additional mathematical macros described [below](#macros-of-the-math-option). |
| `easyold`   | Also define the obsolete environments `EQS`, `EQ*`, `EQS*` and `EQA*`, for old documents. |

```{important}
Numbering only the referenced equations works through the `.aux` file: a
label is numbered once a `\eqref` or `\refeq` to it has been seen. A
document may therefore need **up to three LaTeX runs** before the numbers
and the references are stable (`latexmk` reruns automatically).
```

## Environments

```latex
\begin{EQ}[cols]  ...  \end{EQ}    % default cols: c
\begin{EQA}[cols] ...  \end{EQA}   % default cols: rcl
```

`EQ`
: A display with one number for the whole block. Rows are separated by
  `\\`; the number is placed vertically according to `\eqlabeltop`,
  `\eqlabelbot` or `\eqlabelcenter` (the default).

`EQA`
: A display in which **each row** can have its own number, like
  `eqnarray` but with an arbitrary column specification.

`cols`
: The column specification: `l` (flush left), `r` (flush right),
  `c` (centred). Columns are separated by a small space; writing `.`
  between two letters removes that space, so that the two columns join.
  A wrong letter gives a warning and `c` is used instead.

Inside both environments `\\[dim]` adds `dim` of extra space after a row.

## Labels and references

```latex
\label{name}            % number the equation if `name` is referenced
\label[text]            % show `text` instead of the number
\label[text]{name}      % show `text`; \eqref{name} gives `text`
\label(text)            % show `(text)`
\label(text){name}      % show `(text)`; \eqref{name} gives `(text)`
\yesnumber              % number this equation (or row) anyway
\eqref{name}            % reference in parentheses: (3)
\refeq{name}            % reference without parentheses: 3
```

`\label{name}`
: Inside `EQ`/`EQA`, `\label` is the easyeqn label (the older name
  `\eqlabel` is still accepted). The equation gets a number only if
  `name` is referenced by `\eqref` or `\refeq`.

`\label[text]`, `\label(text)`
: A custom label: it is always shown, it does not advance the equation
  counter, and an optional `{name}` refers to it. Inside `text` the
  character `~` stands for the current equation number (`\theequation`),
  which gives sub-numbers such as `(3.A)`.

`\yesnumber`
: Steps the equation counter and numbers the current equation (or row of
  `EQA`) even if it is not referenced.

`\eqref`, `\refeq`
: Both mark the label as referenced. Use them, not `\ref`: a reference
  made with plain `\ref` does not make the equation numbered. `\eqref` is
  (re)defined at `\begin{document}`, so it is the easyeqn version whatever
  the loading order of `amsmath`.

## Layout commands

| Command | Effect |
|---------|--------|
| `\equationcenter` / `\equationleft` | Centre the equations (default) / set them flush left. |
| `\eqleftmargin{dim}` | Left indentation of flush-left equations (default `\leftmargini`). |
| `\numberright` / `\numberleft` | Numbers on the right (default) / on the left. |
| `\eqlabeltop`, `\eqlabelbot`, `\eqlabelcenter` | Vertical position of the number of a multi-row `EQ` (default: centre). |
| `\eqspacing{skip}` | Space above and below the display (default `12pt plus 3pt minus 3pt`). |
| `\eqcolumnsep{dim}` | Space between columns (default `4pt`). |
| `\eqrowsep{dim}` | Space between rows (default `7pt`). |
| `\eqmulticol{n}{align}{body}` | Span `n` columns with `body`, aligned `l`, `r` or `c`. |

All these settings stay in effect until they are changed again; they are
global, except `\eqlabeltop`, `\eqlabelbot` and `\eqlabelcenter`, which
are local to the current group.

## Macros of the `math` option

```latex
\frac[thickness]{num}{den}   \dfrac{num}{den}   \tfrac{num}{den}
\binom{n}{k}                 \boxed{expr}
\eqbox{expr}                 \eqbox(rule,sep){expr}     % default (.25pt,3pt)
\abs{expr}                   \norm{expr}
\ParDer[vars]{f}             \TotDer[vars]{f}
\SUM{lower}{upper}           \SUM[label]{lower}{upper}
\PROD{lower}{upper}          \PROD[label]{lower}{upper}
\DIV{v}  \GRAD{f}  \LAPLA{f}  \ROTOR{v}  \CURL{v}
\begin{ARRAY}{cols} ... \end{ARRAY}
\begin{MATRIX} ... \end{MATRIX}
```

`\frac`, `\dfrac`, `\tfrac`, `\binom`, `\boxed`
: If `amsmath` is loaded **before** `easyeqn`, its definitions are kept
  and easyeqn only adds the optional rule thickness `\frac[1pt]{a}{b}`.
  Otherwise easyeqn defines them: `\dfrac` is display style, `\tfrac` is
  text style, and both also accept `[thickness]`.

`\eqbox(rule,sep){expr}`
: Frames `expr` (in display style) with a rule of width `rule` at
  distance `sep`.

`\abs{expr}`, `\norm{expr}`
: $|expr|$ and $\|expr\|$ with delimiters that grow (`\left`/`\right`).

`\ParDer[vars]{f}`, `\TotDer[vars]{f}`
: Partial and total derivatives, as fractions or in the inline form
  (`\easyparderinline`, `\easytotderinline`), see
  [below](#partial-and-total-derivatives).

`\SUM`, `\PROD`
: Sums and products with limits below and above; the optional argument is
  shown in parentheses at the top right, as in $\sum^{(10)}$.

`\DIV`, `\GRAD`, `\LAPLA`, `\ROTOR`, `\CURL`
: Differential operators. After `\easyvectorusesymbols` (the default) they
  are written with $\nabla$ ($\nabla\cdot v$, $\nabla f$, $\Delta f$,
  $\nabla\wedge v$); after `\easyvectoruseletters` with words
  (div, grad, rot, curl; `\LAPLA` stays $\Delta$).

`ARRAY`
: A small vertically centred array for use inside formulas, with the same
  column specification as `EQ` and tighter spacing than `array`.

`MATRIX`
: A replacement of plain TeX `\matrix`: centred columns separated by a
  `\quad`, rows ended by `\cr` or `\\`.

### Partial and total derivatives

```latex
\ParDer[vars]{f}       % partial derivative of f
\TotDer[vars]{f}       % total derivative of f, with an upright d
```

`\ParDer` and `\TotDer` take the same arguments. `vars` lists the
variables of differentiation, each a single token (a letter or a macro
such as `\alpha`) or a `{group}`; repeated consecutive variables are
collected into a power, and the total order is written on the
$\partial$ or $\mathrm{d}$ of the numerator. With an empty `{f}` you get
the operator alone.

Each command can be typeset as a fraction (the default) or in the inline
form; the two settings are independent:

| Switch | Effect |
|--------|--------|
| `\easyparderstandard` | `\ParDer` as a fraction (default) |
| `\easyparderinline`   | `\ParDer` in the inline form $\partial_x^2\,\partial_y\,f$ |
| `\easytotderstandard` | `\TotDer` as a fraction (default) |
| `\easytotderinline`   | `\TotDer` in the inline form $\mathrm{d}_x^2\,f$ |

| Input | Fraction form (default) | Inline form |
|-------|-------------------------|-------------|
| `\ParDer[x]{f}` | $\frac{\partial f}{\partial x}$ | $\partial_x\,f$ |
| `\ParDer[xxy]{f}` | $\frac{\partial^3 f}{\partial x^2\,\partial y}$ | $\partial_x^2\,\partial_y\,f$ |
| `\ParDer[xyyz]{f}` | $\frac{\partial^4 f}{\partial x\,\partial y^2\,\partial z}$ | $\partial_x\,\partial_y^2\,\partial_z\,f$ |
| `\TotDer[x]{f}` | $\frac{\mathrm{d} f}{\mathrm{d} x}$ | $\mathrm{d}_x\,f$ |
| `\TotDer[xx]{f}` | $\frac{\mathrm{d}^2 f}{\mathrm{d} x^2}$ | $\mathrm{d}_x^2\,f$ |
| `\TotDer[t]{}` | $\frac{\mathrm{d}}{\mathrm{d} t}$ | $\mathrm{d}_t$ |
| `\TotDer[tt]{\mathbf{x}}` | $\frac{\mathrm{d}^2 \mathbf{x}}{\mathrm{d} t^2}$ | $\mathrm{d}_t^2\,\mathbf{x}$ |

The switches are local to the current group, so
`{\easytotderinline \TotDer[t]{u}}` changes only that formula. With
[easyvector](easyvector.md), put a vector component used as a variable in
braces: `\ParDer[{\x[i,j]}]{f}`.

## Examples

### Basic use of `EQ`

Only the referenced equation is numbered:

```{easyexample} easyeqn/doceqn.2
Two labelled equations, only `eq:1` is referenced.
```

Between `[...]` the columns are declared as in `array`:

```{easyexample} easyeqn/doceqn.3
```

A `.` between two column letters removes the space between them;
`\eqmulticol` spans several columns (example from the `eqnarray` package
documentation by Roland Winkler):

```{easyexample} easyeqn/doceqn.4
```

### Numbering without a reference

```{easyexample} easyeqn/doceqn.5
`\yesnumber` numbers an equation that is not referenced.
```

### The `EQA` environment

Each row has its own number; only the referenced rows and the rows with
`\yesnumber` are numbered:

```{easyexample} easyeqn/doceqn.6
```

### Custom labels

Custom labels are always shown, whether referenced or not:

```{easyexample} easyeqn/doceqn.7
```

The position of the number of a multi-row `EQ` can be changed:

```{easyexample} easyeqn/doceqn.8
```

### Sub-numbering

Instead of a `subequations` environment, use `~` (the current number)
inside a custom label; `\yesnumber` is needed to step the counter:

```{easyexample} easyeqn/doceqn.9
```

### Flush-left equations, numbers on the left

The options `fleqn` and `leqno`, or the commands `\equationleft` and
`\numberleft` used locally (restore the defaults with `\equationcenter`
and `\numberright`), give:

```{easyexample} easyeqn/doceqn.10
```

### Spacing

```{easyexample} easyeqn/doceqn.11
Larger row, column and display spacing.
```

### Fractions, binomials, boxes

```{easyexample} easyeqn/doceqn.12
`\frac` with an optional rule thickness, `\dfrac`, `\tfrac`, `\binom`, `\boxed`.
```

```{easyexample} easyeqn/doceqn.13
`\eqbox` with the default and with explicit rule width and separation.
```

```{easyexample} easyeqn/doceqn.14
`\norm` and `\abs`.
```

### Derivatives

```{easyexample} easyeqn/doceqn.15
Each variable is a single token or a group `{...}`.
```

With [easyvector](easyvector.md), a vector component used as a
variable must be enclosed in braces:

```{easyexample} easyeqn/doceqn.16
```

otherwise the result is wrong:

```{easyexample} easyeqn/doceqn.17
```

### Differential operators, sums and products

```{easyexample} easyeqn/doceqn.18
```

```{easyexample} easyeqn/doceqn.19
`\SUM` without and with the optional label.
```

```{easyexample} easyeqn/doceqn.20
```

### `ARRAY` and `MATRIX`

```{easyexample} easyeqn/doceqn.21
`array` (left) and `ARRAY` (right).
```

```{easyexample} easyeqn/doceqn.22
Plain TeX `\matrix` (left) and `MATRIX` (right).
```
