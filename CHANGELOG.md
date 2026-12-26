# Changelog

## 5.3 — 2026-12-26

Packages: easy v2.3, easyeqn v2.0, easymat v0.6, easybmat v1.2,
easytable v1.3, easyvector v1.1, easybib v0.8. They now require LaTeX
2020-10 or later.

### Fixed

- **easyeqn**: `\label` inside `EQ`/`EQA` failed with the current
  `hyperref` (`\ltx@label` no longer exists).
- **easyeqn**: with `amsmath` loaded *after* easyeqn, `\eqref` was
  replaced by the amsmath one and referenced equations were never numbered;
  `\eqref` is now defined again at `\begin{document}`.
- **easyeqn** (`math`): `\tfrac` used script style instead of text style;
  `\dfrac` left display style active for the rest of the formula.
- **easyeqn** (`allnumber`): after the first unreferenced `\label` all the
  following equations kept the same number.
- **easyeqn** (`math`): with `amsmath` loaded first, its `\frac`, `\dfrac`,
  `\tfrac`, `\binom`, `\boxed` are kept (no more "Foreign command \over"
  warnings); `\frac[thickness]{a}{b}` still works.
- **easybib**: in classes without `\bibname` (e.g. `article`) `\refname`
  was overwritten with "Bibliography".
- **easyvector** (`definevectors`): `\ss`, `\SS`, `\tt` were all saved in
  `\oldaa`; they are now saved in `\oldss`, `\oldSS`, `\oldtt`.
  The copies are made with `\DeclareCommandCopy`, so `\oldtt` works
  (`\tt` is a robust command and `\let` copied only its wrapper).
- **easyvector** (`spacesep`): the separator was `\smallskip`, a vertical
  skip, so the indices came out joined; it is now a thin space `\,`.
- **easymat/easybmat/easytable**: more than 30 rows or columns gave
  "Missing number" errors; the limit is gone.
- **easymat/easybmat/easytable**: the test for an empty `\addpath` list was
  always false.

### Added

- **easyeqn** (`math`): `\easytotderinline` / `\easytotderstandard` select
  the inline form (d<sub>x</sub><sup>2</sup> f) or the fraction form
  (default) of the total derivative `\TotDer`, independently of
  `\easyparderinline` / `\easyparderstandard` for `\ParDer`.

### Changed

- Modern package headers (`\ProvidesPackage` with date, version and
  description; no global `\filedate`/`\fileversion`), LPPL 1.3c.
- Removed the unused macro `\prova` and the dead code at the end of
  `easyeqn.sty`.

### Repository

- `macros/` → `tex/`, `doc/` → `easy_doc/` (examples of each manual in
  `examples/`, shared layout in `common/easydoc.sty`).
- latex2html files (`perl/`, `html.sty`, …) and `easyeqn.hyp` moved to
  `legacy/`.
- New: `Rakefile` (`rake pdf`, `rake test`, `rake doc`, `rake doc_install`),
  `easy_doc/latexmkrc`, regression tests in `tests/`, online documentation
  in `doc_generate/` (Sphinx), published in `docs/`.
- New: `LICENSE` (text of LPPL 1.3c; the previous releases were under
  LPPL 1), `rake ctan` (CTAN upload archive with TDS zip) and the upload
  data in `ctan/SUBMISSION.md`.
