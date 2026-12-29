"""Colours and small SVG helpers shared by every picture on the page."""

from html import escape

MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"

THEMES = {
    "dark": dict(panel="#11161d", line="#2b333d", text="#e8edf2", dim="#8e9aa7",
                 lead="#f5b83d", live="#35b8a6", soft="#17403d", bad="#f0604d", ink="#0d1117"),
    "light": dict(panel="#f7f9fa", line="#d3dae0", text="#17202a", dim="#5b6774",
                  lead="#b87400", live="#0b7f72", soft="#cdeae6", bad="#c93a28", ink="#ffffff"),
}


def text(x, y, s, fill, size=16, anchor="start", weight=400, font=MONO, extra=""):
    return (f'<text x="{x:g}" y="{y:g}" fill="{fill}" font-size="{size}" font-family="{font}" '
            f'font-weight="{weight}" text-anchor="{anchor}" {extra}>{escape(str(s))}</text>')


def rect(x, y, w, h, fill="none", stroke="none", r=6, extra=""):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" '
            f'fill="{fill}" stroke="{stroke}" {extra}/>')


def svg(w, h, title, body, css=""):
    # Animation is decoration: with reduced motion every picture is complete.
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{escape(title)}"><title>{escape(title)}</title>'
            f"<style>{css}@media (prefers-reduced-motion:reduce)"
            "{*{animation:none!important}.moving{display:none}}</style>"
            f'{"".join(body)}</svg>\n')


def picture(name, alt, width=None):
    size = f' width="{width}"' if width else ""
    return (f'<picture><source media="(prefers-color-scheme: dark)" srcset="assets/{name}-dark.svg">'
            f'<img src="assets/{name}-light.svg" alt="{escape(alt)}"{size}></picture>')
