# Compatibility

## Requirements

- LaTeX 2020-10-01 or later (the packages declare
  `\NeedsTeXFormat{LaTeX2e}[2020/10/01]`).
- pdfLaTeX, LuaLaTeX or XeLaTeX.
- `easymat`, `easybmat`, `easytable`, `easyeqn` and `easybib` load the
  common file `easy.sty`, which must be installed with them but is not
  loaded directly.
- License: LaTeX Project Public License 1.3c or later.

Current versions (2026/12/26): easy 2.3, easyeqn 2.0, easymat 0.6,
easybmat 1.2, easytable 1.3, easyvector 1.1, easybib 0.8.

## Other packages

amsmath
: `easyeqn` works with `amsmath` loaded before or after it, and `\eqref` is
  always the easyeqn version (it is redefined at `\begin{document}`), so
  only referenced equations are numbered in either case. With the `math`
  option, load `amsmath` **first**: its `\frac`, `\dfrac`, `\tfrac`,
  `\binom` and `\boxed` are then kept and `\frac[thickness]{a}{b}` still
  works. If `amsmath` comes after `easyeqn`, its `\frac` replaces the
  easyeqn one and the optional thickness is lost.

hyperref
: `easyeqn` works with current versions of `hyperref` (which patch
  `\label` through the kernel hooks) and with old versions (which saved
  the kernel `\label` in `\ltx@label`).

showkeys
: Supported by `easyeqn`: the name of the label of an `EQ` or `EQA`
  equation is shown in a box in the margin, on the side of the equation
  number.

babel
: Languages that make `;`, `:`, `!` or `?` active characters (French, for
  example) break the rule codes `:` and `;` of `easymat`, `easybmat` and
  `easytable` and the `;` and `!` of the `easyvector` index syntax:
  compilation stops with errors. Turn the shorthands off where these
  packages are used, for example with `\shorthandoff{;:!?}` after
  `\begin{document}`. Languages without such shorthands (English,
  Italian, …) need nothing.

natbib, cite, biblatex
: `easybib` redefines `\@biblabel` (through `\refstyle`), `\@cite`
  (through `\citestyle`) and, with `definethebibliography`, the
  `thebibliography` environment. It is not meant to be combined with
  packages that also manage citations and bibliography labels; `natbib`,
  for instance, has its own `\citestyle`.

Standard commands overridden
: The `definevectors` option of `easyvector` redefines `\aa`, `\AA`,
  `\gg`, `\ll`, `\ss`, `\SS` and `\tt`; the originals are saved as
  `\oldaa`, `\oldAA`, `\oldgg`, `\oldll`, `\oldss`, `\oldSS` and
  `\oldtt`. Mind that `\gg` and `\ll` are the relations $\gg$ and $\ll$.

## Limits and caveats

- **easyeqn**: numbering only the referenced equations needs up to three
  LaTeX runs. Reference equations with `\eqref` or `\refeq`; plain `\ref`
  does not make an equation numbered. `\label` is disabled (with a
  warning) in the starred environments of the `easyold` option.
- **easyeqn**: the variables of `\ParDer` and `\TotDer` must be single
  tokens or groups `{...}`; a vector component of `easyvector` must be
  written in braces.
- **easymat, easybmat, easytable**: environments can be nested up to 8
  levels; the number of rows and columns is not limited (it was 30 before
  December 2026).
- **easymat**: every row of `MAT`, the last one included, must end with
  `\\`, and `\addpath` must come before the last `\\`.

## What changed in December 2026

All packages
: Modern package headers (`\NeedsTeXFormat` with the 2020-10 format,
  dated `\ProvidesPackage`), LPPL 1.3c notice.

easy 2.3
: Removed the limit of 30 rows and 30 columns of `MAT`, `BMAT` and
  `TAB`; removed an unused internal macro.

easyeqn 2.0
: - Works with current `hyperref`.
  - `\eqref` is defined again at `\begin{document}`, so a later
    `amsmath` no longer replaces it (before, referenced equations were
    never numbered in that case).
  - With `amsmath` loaded first, the `math` option keeps the `amsmath`
    `\frac`, `\dfrac`, `\tfrac`, `\binom` and `\boxed`;
    `\frac[thickness]{a}{b}` still works.
  - Without `amsmath`: `\tfrac` is now text style, and `\dfrac` no longer
    leaks display style to what follows.
  - New `\easytotderinline` and `\easytotderstandard` (default) select
    the inline form $\mathrm{d}_x^2\,f$ or the fraction form of
    `\TotDer`, independently of `\easyparderinline` and
    `\easyparderstandard` for `\ParDer`.
  - `allnumber` numbers every equation: a label that is not referenced
    now also gets a number (the `warning` option still warns about it).

easymat 0.6, easybmat 1.2, easytable 1.3
: Fixed the internal test on an empty list of paths (`\addpath`).

easytable 1.3
: The misspelled option `thiklines` is kept as an alias of `thicklines`.

easyvector 1.1
: With `definevectors`, `\ss`, `\SS` and `\tt` were all saved in
  `\oldaa`; they are now saved in `\oldss`, `\oldSS` and `\oldtt`.
  The option `spacesep` used `\smallskip`, a vertical skip that left the
  indices joined; it now puts a thin space `\,` between them.

easybib 0.8
: `\bibname` was not defined (the code overwrote `\refname` instead); it
  is now defined as “Bibliography” when the class does not define it.
