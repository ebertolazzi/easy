# easybib

`easybib` (v0.8, 2026/12/26) writes bibliography entries by hand in the
style of the AMS-TeX reference macros: each entry is a list of tagged
fields (`\by`, `\title`, `\jour`, …) that are typeset with their own font
and punctuation, in a fixed order. The formats, the order of the fields,
the style of the labels and of the citations can all be changed, and new
entry types can be defined.

{download}`PDF manual </_generated/pdf/easybib-doc.pdf>`

```{tip}
For new documents BibTeX or `biblatex` with a `.bib` database is the
modern choice. `easybib` is useful for short, hand-written reference lists
and for old documents that use it.
```

## Loading

```latex
\usepackage[definethebibliography]{easybib}
```

| Option                  | Meaning |
|-------------------------|---------|
| `definethebibliography` | Replace `thebibliography` with a version that accepts a custom title, sectioning command and extra space (see below). |

`\refname` (“References”) and `\bibname` (“Bibliography”) are defined if
the document class does not define them.

With `definethebibliography` the environment becomes

```latex
\begin{thebibliography}[title](\cmd,space){widest label}
  ...
\end{thebibliography}
```

where `title` replaces `\refname`, `\cmd` replaces the default
`\section*`, and `space` is added before the first entry (default `0pt`).
Both optional arguments may be omitted.

## Entries

```latex
\paperref[display label]{key}  fields ...  \endref[punct]
\bookref[display label]{key}   fields ...  \endref[punct]
\moreref[punct]{paper|book}
```

`\paperref`, `\bookref`
: Start an entry of type paper or book with citation key `key`; the
  optional `display label` replaces the number in the label, as the
  optional argument of `\bibitem` does.

`\endref[punct]`
: Closes the entry and writes `punct` after it (default `;`); write
  `\endref[.]` for the last entry.

`\moreref[punct]{paper|book}`
: Continues the same entry with another paper or book, under the same
  label, preceded by `punct` (default `;`), for example
  `\moreref[, see also:]{paper}`.

Each field command takes the text up to the next field command. Its
punctuation is printed before it, except for the first field written in
the entry, and the fields are output in the order of the list of the
entry type, whatever the order in which they are written. The field
commands have this meaning only inside an entry: elsewhere `\title` and
the others keep their usual definitions.

Book fields, in their default output order:

| Field       | Punctuation | Format |
|-------------|-------------|--------|
| `\by`       | none        | bold |
| `\bysame`   | none        | a 3em rule in place of the authors |
| `\title`    | `,`         | small caps |
| `\bookinfo` | `,`         | roman |
| `\publ`     | `,`         | roman |
| `\publaddr` | `,`         | roman |
| `\pages`    | `,`         | roman |
| `\yr`       | `,`         | roman |
| `\lang`     | none        | `(` … `)` |
| `\transl`   | `,`         | roman |

Paper fields, in their default output order:

| Field        | Punctuation | Format |
|--------------|-------------|--------|
| `\by`        | none        | bold |
| `\bysame`    | `,`         | a 3em rule in place of the authors |
| `\title`     | `,`         | italic |
| `\transl`    | none        | current font |
| `\jour`      | `,`         | roman |
| `\toappear`  | none        | `(to appear` … `)` |
| `\inbook`    | `,`         | roman |
| `\publ`      | `,`         | roman |
| `\eds`       | none        | `(` … `, eds.)` |
| `\publaddr`  | `,`         | roman |
| `\vol`       | none        | bold |
| `\yr`        | none        | `(` … `)` |
| `\pages`     | `,`         | roman |
| `\finalinfo` | `,`         | roman |
| `\lang`      | none        | `(` … `)` |

The order is given by the macros

```latex
\def\booklist{by,bysame,title,bookinfo,publ,publaddr,pages,yr,lang,transl}
\def\paperlist{by,bysame,title,transl,jour,toappear,inbook,publ,eds,%
               publaddr,vol,yr,pages,finalinfo,lang}
```

Redefine them, keeping the same field names, to change the order; for
example move `yr` after `pages` in `\paperlist`.

## Customization

```latex
\bibsetfmt[type,field]{punct}{begin}{end}
\bibdefinestyles{type}
\refstyle{A|B|C}
\citestyle{A|B|C}
```

`\bibsetfmt[type,field]{punct}{begin}{end}`
: Sets the punctuation before `field` of entry type `type` (`paper`,
  `book` or a new one) and the code put before and after its text, for
  example `\bibsetfmt[paper,by]{,}{\itshape}{:}`.

`\bibdefinestyles{type}`
: Defines a new entry type: with `\typelist` defined as a comma-separated
  list of field names, it defines the command `\typeref` and the fields,
  with the default format (punctuation `,`, roman font).

`\refstyle{A|B|C}`
: Style of the labels in the bibliography: `A` gives `1.`, `B` gives
  `[1]`, `C` gives no label. The default is `A`. Use it before
  `\begin{thebibliography}`.

`\citestyle{A|B|C}`
: Style of `\cite`: `A` gives `[1, 2]` (the default), `B` a small
  superscript `[1, 2]`, `C` a small superscript without brackets.

## Examples

### Closing the last entry

```{easyexample} easybib/docbib.2
`\endref[.]` closes the list with a period.
```

### A bibliography from the AMS-TeX documentation

The example of the AMS-TeX manual written with easybib; it shows
`\bysame`, `\moreref`, `\inbook` with `\eds`, and `\transl`:

```{easyexample} easybib/docbib.3
```

### Display labels

```{easyexample} easybib/docbib.4
`\refstyle{B}` with alphabetic display labels.
```

### Citation styles

With the bibliography

```latex
\begin{thebibliography}{AA}
\bookref{book:1}
  \by B. Coomes
  \title Polynomial flows, symmetry groups, and conditions
         sufficient for injectivity of maps
  \bookinfo Ph.D. thesis, Univ. Nebraska--Lincoln
  \yr 1988
\endref
\paperref{art:1}
  \bysame
  \title The Lorenz system does not have a polynomial flow
  \jour J. Differential Equations
  \toappear
\endref
\paperref{art:2}
  \by J. Guckenheimer, P. Holmes, M. Martineau, and L. P. Robinson
  \title Nonlinear oscillations, dynamical systems, and
         bifurcations of vector fields
  \publ Springer-Verlag \publaddr New York
  \yr 1983
\endref[.]
\end{thebibliography}
```

the three citation styles give:

```{easyexample} easybib/docbib.5
```

### A new entry type

A type `tales` with an author in small caps inside a frame, an italic
title and a bold year in parentheses; the bibliography uses the
`definethebibliography` syntax for its title and extra space:

```{easyexample} easybib/docbib.6
```
