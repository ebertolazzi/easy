"""Sphinx directive ``easyexample``: the source of an example of the EASY
manuals next to its typeset output.

Usage (MyST)::

    ```{easyexample} easymat/docmat.3
    Optional caption.
    ```

The argument is ``<package>/<example>``; the files
``_generated/<package>/<example>.tex`` and ``.svg`` are produced by
``rake examples`` from ``easy_doc/<package>/examples/<example>.tex``.
"""
from pathlib import Path

from docutils import nodes
from sphinx.util.docutils import SphinxDirective


class EasyExample(SphinxDirective):
    required_arguments = 1
    has_content = True

    def run(self):
        name = self.arguments[0].strip()
        rel = f"/_generated/{name}"
        _, tex_path = self.env.relfn2path(rel + ".tex", self.env.docname)
        tex = Path(tex_path)
        if not tex.exists():
            msg = f"easyexample: {tex} not found (run `rake examples`)"
            return [self.state.document.reporter.warning(msg, line=self.lineno)]
        self.env.note_dependency(tex_path)

        box = nodes.container(classes=["easy-example"])
        if self.content:
            caption = nodes.paragraph(classes=["easy-example-caption"])
            parsed, _ = self.state.inline_text("\n".join(self.content), self.lineno)
            caption += parsed
            box += caption
        code = tex.read_text(encoding="utf-8").rstrip() + "\n"
        literal = nodes.literal_block(code, code, language="latex")
        box += literal
        out = nodes.container(classes=["easy-example-output"])
        out += nodes.image(uri=rel + ".svg", alt=f"output of {name}")
        box += out
        return [box]


def setup(app):
    app.add_directive("easyexample", EasyExample)
    return {"version": "1.0", "parallel_read_safe": True, "parallel_write_safe": True}
