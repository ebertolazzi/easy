# easytable

`easytable` (v1.3, 2026/12/26) provides the `TAB` environment: the
[easybmat](easybmat.md) `BMAT` environment with the entries in **text
mode** instead of math mode. It writes tables whose columns, rows or both
are balanced to equal sizes, with rules of several kinds between rows and
columns, all declared in two preambles.

{download}`PDF manual </_generated/pdf/easytable-doc.pdf>`

## Loading

```latex
\usepackage[thinlines]{easytable}   % or [thicklines]
```

| Option       | Meaning |
|--------------|---------|
| `thinlines`  | Thinner rules: solid `0.7pt`, dashed/dotted `0.5pt`. |
| `thicklines` | Thicker rules: solid `1.5pt`, dashed/dotted `1.2pt`. |
| `thiklines`  | Misspelled alias of `thicklines`, kept for old documents. |

Without options solid rules are `1pt` and dashed/dotted rules `0.7pt`
thick.

## The `TAB` environment

```latex
\begin{TAB}(eq,mx,my)[ex,MX,MY]{cols}{rows}
  a & b & ... & n \\
  ...
\end{TAB}
```

The arguments are those of `BMAT`:

`(eq,mx,my)`
: Balancing `eq` (`@` none, the default; `r` equal row heights; `c` equal
  column widths; `b` both; `e` square cells) and minimum width `mx` and
  height `my` of every cell.

`[ex,MX,MY]`
: Extra space `ex` around each entry (default `2pt`) and minimum total
  width `MX` and height `MY` of the table.

`{cols}`
: Column alignments `l`, `c`, `r` with rule codes between them.

`{rows}`
: Row alignments `t`, `c`, `b` with rule codes between them.

The rule codes are those of [easybmat](easybmat.md#rule-codes): nothing or
`@` (none), `|` (solid), `:` (dashed), `;` (dot-dash), `.` (dotted), `0`
to `9` (solid of increasing thickness). Paths of rules are drawn with
`\addpath`, also as in `easybmat`. `TAB` can be nested up to 8 levels
deep and has no limit on the number of rows and columns.

The table is set as a single box (`\mbox`), so it can be put in a
paragraph, in a `center` environment or in a float like any other box.
Spaces around the entries are removed.

## Examples

```{easyexample} easytable/doctable.1
Square cells with dashed rules; on the right the dashes are shortened with
\easydashlen{2pt}\easydashsep{1pt}.
```


```latex
\begin{center}
  \begin{TAB}(e,1cm,1cm){|c|c|}{|c|c|}
    one   & two  \\
    three & four
  \end{TAB}
  \qquad
  \begin{TAB}(c)[4pt]{|l:r|}{|t|b|}
    first          & second \\
    a longer entry & x
  \end{TAB}
\end{center}
```

The first table has square cells of at least 1 cm; the second has columns
of equal width, a dashed rule between them, the first row aligned at the
top and the second at the bottom. For more examples of the arguments see
the [easybmat](easybmat.md) page: the same code works with `TAB` once the
entries are written in text mode.
