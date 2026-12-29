"""Neon palette and small SVG helpers shared by every picture on the page."""

from html import escape

MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"

# One palette for both GitHub themes: every picture paints its own night sky.
T = dict(panel="#0a0817", line="#3a2f66", text="#f1eeff", dim="#a29bcb", lead="#fcee0a",
         live="#00e5ff", soft="#06384a", bad="#ff2e74", ink="#07050f")


def text(x, y, s, fill, size=16, anchor="start", weight=400, font=MONO, extra=""):
    return (f'<text x="{x:g}" y="{y:g}" fill="{fill}" font-size="{size}" font-family="{font}" '
            f'font-weight="{weight}" text-anchor="{anchor}" {extra}>{escape(str(s))}</text>')


def rect(x, y, w, h, fill="none", stroke="none", r=0, extra=""):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" '
            f'fill="{fill}" stroke="{stroke}" {extra}/>')


def plate(x, y, w, h, fill, stroke, cut=14, extra=""):
    """A panel with its top-left and bottom-right corners cut off."""
    return (f'<path d="M{x + cut:g} {y:g}H{x + w:g}V{y + h - cut:g}L{x + w - cut:g} {y + h:g}H{x:g}V{y + cut:g}Z" '
            f'fill="{fill}" stroke="{stroke}" {extra}/>')


def panel(x, y, w, h, accent, cut=18):
    """A plate with scanlines and a lit edge."""
    return (plate(x, y, w, h, T["panel"], T["line"], cut) + plate(x, y, w, h, "url(#scan)", "none", cut)
            + f'<path d="M{x:g} {y + cut + 46:g}V{y + cut:g}L{x + cut:g} {y:g}H{x + cut + 90:g}" fill="none" '
              f'stroke="{accent}" stroke-width="3" filter="url(#glow)"/>'
            + f'<path d="M{x + w:g} {y + h - cut - 26:g}V{y + h - cut:g}L{x + w - cut:g} {y + h:g}H{x + w - cut - 50:g}" '
              f'fill="none" stroke="{accent}" stroke-width="3"/>')


DEFS = ('<defs><filter id="glow" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="3.2" result="b"/>'
        '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
        '<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse">'
        '<path d="M0 .5H4" stroke="#8f7bff" stroke-opacity=".09"/></pattern></defs>')


def svg(w, h, title, body, css=""):
    # Animation is decoration: with reduced motion every picture is complete.
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{escape(title)}"><title>{escape(title)}</title>'
            f"<style>{css}@media (prefers-reduced-motion:reduce)"
            "{*{animation:none!important}.moving{display:none}}</style>"
            f'{DEFS}{"".join(body)}</svg>\n')


def image(name, alt, width):
    return f'<img src="assets/{name}.svg" alt="{escape(alt)}" width="{width}">'
