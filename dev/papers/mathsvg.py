"""Equations for the papers: turns the TeX in $...$ and $$...$$ into SVG pictures drawn by matplotlib's mathtext,
so the PDF needs no LaTeX and no browser. Used by build_papers.py as a filter on pandoc's JSON.

© 2026 Malcolm Syme · mcsyme11@gmail.com
"""
import base64
import io

import matplotlib

matplotlib.use("Agg")
from matplotlib import rcParams  # noqa: E402
from matplotlib.font_manager import FontProperties  # noqa: E402
from matplotlib.mathtext import MathTextParser, math_to_image  # noqa: E402

rcParams["mathtext.fontset"] = "stix"     # a serif maths font that sits well beside Gelasio
rcParams["svg.fonttype"] = "path"          # glyphs as outlines: the same on every device
rcParams["savefig.transparent"] = True     # no white box behind equations on the cream page
INK = "#141B26"
_parser = MathTextParser("path")


class MathError(ValueError):
    pass


def svg(tex, size_pt, display=False):
    """Returns (data URI, width pt, height pt, depth pt) for one equation."""
    s = "$" + tex.strip() + "$"
    prop = FontProperties(size=size_pt)
    try:
        w, h, d, *_ = _parser.parse(s, dpi=72, prop=prop)
        buf = io.BytesIO()
        math_to_image(s, buf, prop=prop, dpi=72, format="svg", color=INK)
    except Exception as e:  # mathtext's own message says what it couldn't read
        raise MathError(f"can't draw the equation {tex!r}: {str(e).splitlines()[0]}") from None
    uri = "data:image/svg+xml;base64," + base64.b64encode(buf.getvalue()).decode()
    return uri, w, h, d


def _walk(x, fn):
    if isinstance(x, list):
        return [_walk(i, fn) for i in x]
    if isinstance(x, dict):
        r = fn(x)
        if r is not None:
            return r
        return {k: _walk(v, fn) for k, v in x.items()}
    return x


def filter_ast(ast, size_pt=11, errors=None):
    """Replaces every Math node in a pandoc JSON document with an <img> of the equation."""
    def fn(node):
        if node.get("t") != "Math":
            return None
        kind, tex = node["c"][0]["t"], node["c"][1]
        display = kind == "DisplayMath"
        try:
            uri, w, h, d = svg(tex, size_pt * (1.12 if display else 1.0), display)
        except MathError as e:
            if errors is not None:
                errors.append(str(e))
            return {"t": "Code", "c": [["", [], []], tex]}
        alt = tex.replace('"', "&quot;").replace("<", "&lt;")
        if display:
            html = f'<span class="eq"><img src="{uri}" alt="{alt}" style="width:{w:.2f}pt;height:{h:.2f}pt"></span>'
        else:
            html = (f'<img class="m" src="{uri}" alt="{alt}" '
                    f'style="width:{w:.2f}pt;height:{h:.2f}pt;vertical-align:{-d:.2f}pt">')
        return {"t": "RawInline", "c": ["html", html]}
    return _walk(ast, fn)
