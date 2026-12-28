# easyvector

`easyvector` (v1.1, 2026/12/26) gives a C-like syntax for vectors,
matrices and their components. A macro defined by `\newvector` prints a
bold symbol when used alone (*vector mode*) and the plain symbol with
subscripts and superscripts when followed by `[...]` (*scalar mode*).
After `\newvector(x)[xv]`, `\xv` gives $\mathbf{x}$, `\xv[i,j]` gives
$x_{i,j}$ and `\xv[i;k]` gives $x_i^k$.

{download}`PDF manual </_generated/pdf/easyvector-doc.pdf>`

## Loading

```latex
\usepackage[definevectors]{easyvector}
```

| Option          | Meaning |
|-----------------|---------|
| `definevectors` | Predefine `\AA` … `\ZZ` and `\aa` … `\zz` as vectors of the corresponding letter, and the bold Greek vectors `\Balpha`, `\Bbeta`, … `\Bomega`, `\BGamma` … `\BOmega` (also the `var` forms, such as `\Bvarepsilon`). |
| `spacesep`      | Separate the indices with a thin space instead of a comma: `\x[i,j]` gives $x_{i\,j}$. |
| `boldcm`        | Take the bold and the normal symbols from the Computer Modern math italic (`cmm`) instead of `\mathbf`/`\mathit`. |
| `boldcc`        | Take them from the Concrete Roman italic (`ccr`). |

```{warning}
`definevectors` redefines seven standard commands: `\aa` (å), `\AA` (Å),
`\gg` and `\ll` (the relations $\gg$, $\ll$), `\ss` (ß), `\SS` and `\tt`.
The originals are saved as `\oldaa`, `\oldAA`, `\oldgg`, `\oldll`,
`\oldss`, `\oldSS`, `\oldtt`. In particular `\gg` and `\ll` no longer
give the relations; write `\oldgg` and `\oldll`, or the amssymb/kernel
alternatives, in formulas.
```

## Defining vectors

```latex
\newvector[\scalar,\vector]{name}      % two arbitrary symbols
\newvector(letter)[name]               % \mathit{letter} / \mathbf{letter}
\newvectora{symbol}{name}              % the same symbol in both modes
\newcustomvector[\scalar,\vector]{name}\indexmacro
```

`\newvector[\scalar,\vector]{name}`
: Defines `\name`, which prints `\vector` in vector mode and `\scalar` in
  scalar mode. `name` is written without the backslash; if `\name`
  already exists a warning is given and nothing is defined.

`\newvector(letter)[name]`
: Shortcut for `\newvector[\mathit{letter},\mathbf{letter}]{name}`.

`\newvectora{symbol}{name}`
: Uses the same `symbol` in both modes.

`\newcustomvector[\scalar,\vector]{name}\indexmacro`
: Like `\newvector`, but the indices are typeset by `\indexmacro`, which
  receives the `[...]` part and reads it with its own syntax.

## Index syntax

```latex
\name                     % vector mode: bold symbol
\name[i,j,...,k;x,...,z]  % scalar mode: subscripts i,j,...,k; superscripts x,...,z
\name![...]               % vector mode with indices
\name[@,j]                % @ prints a bullet and forces vector mode
```

`,`
: Separates the indices.

`;`
: Separates the subscripts from the superscripts.

`!`
: Before `[`, keeps the bold symbol although indices follow.

`@`
: Prints $\bullet$ as an index and switches to vector mode, as in
  $\mathbf{A}_{\bullet,j}$ for the $j$-th column of a matrix.

The number of indices is not limited, and the indices may contain other
vectors with indices (the parser keeps track of nested brackets). Inside
`\ParDer` and `\TotDer` of [easyeqn](easyeqn.md) put a component in
braces: `\ParDer[{\x[i]}]{f}`.

## Examples

### `\newvector`

```{easyexample} easyvector/docvector.1
Vector mode and scalar mode with two arbitrary symbols.
```

Indices can contain other vectors with indices:

```{easyexample} easyvector/docvector.2
```

### Vector mode with indices

```{easyexample} easyvector/docvector.3
```

### Custom indices

The macro given to `\newcustomvector` reads the indices with its own
syntax:

```{easyexample} easyvector/docvector.4
```

### The `definevectors` option

```{easyexample} easyvector/docvector.5
```

### The `@` convention

```{easyexample} easyvector/docvector.6
`@` gives a bullet index and forces vector mode.
```
