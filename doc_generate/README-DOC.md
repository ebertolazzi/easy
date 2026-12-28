# Online documentation

Sources of the web site of the EASY macros (Sphinx, theme
`pydata-sphinx-theme`, pages in MyST Markdown).

## Environment

The tools come from the conda environment `doxygen-doc` shared with the
other projects (Sphinx, myst-parser, pydata-sphinx-theme, sphinx-design,
sphinx-copybutton); `DOC_CONDA_ENV` selects another one. TeX Live provides
`pdflatex`, `latexmk` and `pdfcrop`; poppler provides `pdftocairo`.

## Build

From the repository root:

```bash
rake doc          # build the site in doc_generate/build/html
rake doc_install  # build it and copy it into ../docs (published site)
rake doc_clean    # remove doc_generate/build and doc_generate/_generated
```

`rake doc` runs, in order:

1. `rake examples`: every example shown with its output in a manual
   (`\EXAMPLE`, `\EXAMPLEA`, `\EXAMPLESPLIT`, `\FRAMECODE` in
   `easy_doc/<package>/doc*.tex`) is typeset alone with the preamble of
   the manuals, cropped and converted to SVG in `_generated/<package>/`;
   it is redone only when the example or a `.sty` file changes;
2. `rake doc_pdf`: the PDF manuals are built with latexmk and copied into
   `_generated/pdf/`;
3. `sphinx-build`, through `conda run` if `sphinx-build` is not on `PATH`.

## Writing pages

An example of a manual is shown, source and output, with

````md
```{easyexample} easymat/docmat.3
Optional caption.
```
````

(directive defined in `_ext/easyexample.py`). A PDF manual is linked with
``{download}`PDF manual </_generated/pdf/easymat-doc.pdf>` ``.
