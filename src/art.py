"""Draw the static artwork: the banner, project cards and buttons.

Run `python src/art.py` after changing a project's numbers. Every figure here
is copied from the README or benchmark report of the project it describes.
"""

from __future__ import annotations

import math

from draw import ASSETS, write_buttons
from theme import SANS, THEMES, rect, svg, text

SESSION = [
    ("go test ./chaos -run TestRandomFaultSchedules", "raftkv: 1,000 fault schedules per push, checked for linearizability"),
    ("./build/bench/nanolob_bench", "nanolob: 33 ns median order add, no heap allocation while matching"),
    ("python -m tinyserve.bench.sweep_pareto --rates 8", "tinyserve: p99 time to first token 3.10 s -> 0.46 s"),
    ("pitwall backtest --seasons 2025", "pitwall: 2.47 places mean error on a season it never saw"),
]


def hero(t):
    total = 18
    css, body = [], [
        text(4, 62, "Srisailesh", t["text"], 62, weight=800, font=SANS, extra='letter-spacing="-1.5"'),
        text(6, 100, "I build systems and ML infrastructure from scratch, then try to break them.",
             t["dim"], 21, font=SANS),
        rect(1, 126, 838, 292, t["panel"], t["line"], 12),
    ]
    for i, (cmd, out) in enumerate(SESSION):
        y = 164 + i * 64
        a = i * 22
        b, c = a + 10, a + 12
        css.append(f"@keyframes t{i}{{0%,{a}%{{width:0}}{b}%,97%{{width:800px}}100%{{width:0}}}}"
                   f"@keyframes o{i}{{0%,{b}%{{opacity:0}}{c}%,97%{{opacity:1}}100%{{opacity:0}}}}"
                   f".t{i}{{animation:t{i} {total}s -1.7s steps(60) infinite}}.o{i}{{animation:o{i} {total}s -1.7s infinite}}")
        body.append(f'<clipPath id="c{i}"><rect class="t{i}" x="20" y="{y - 22}" width="800" height="32"/></clipPath>')
        body.append(f'<g clip-path="url(#c{i})">{text(26, y, "$", t["lead"], 18, weight=700)}'
                    f'{text(46, y, cmd, t["text"], 18, weight=600)}</g>')
        body.append(f'<g class="o{i}">{text(46, y + 26, out, t["live"], 17)}</g>')
    return svg(840, 420, "Srisailesh. I build systems and ML infrastructure from scratch, then try to break them.",
               body, "".join(css))


def card(t, name, lang, line, art, css=""):
    body = [rect(1, 1, 398, 238, t["panel"], t["line"], 12), text(22, 38, name, t["text"], 24, weight=700),
            text(378, 37, lang, t["dim"], 15, "end")]
    body += [text(22, 64 + i * 21, part, t["dim"], 16, font=SANS) for i, part in enumerate(line)]
    return svg(400, 240, f"{name}: {' '.join(line)}", body + art, css)


def raftkv(t):
    art = []
    for row in range(3):
        y = 108 + row * 40
        for col in range(8):
            art.append(rect(22 + col * 45, y, 40, 30, t["soft"], t["live"], 5, f'class="e r{row}c{col}"'))
    css = "@keyframes e{0%{opacity:.12}8%,85%{opacity:1}100%{opacity:.12}}.e{animation:e 6s infinite both}"
    css += "".join(f".r{r}c{c}{{animation-delay:{c * .45 + r * .16 - 5:.2f}s}}" for r in range(3) for c in range(8))
    return card(t, "raftkv", "Go", ["Linearizable key-value store on my own", "Raft, with live shard migration"], art, css)


def nanolob(t):
    sizes = [[150, 118, 92, 56, 30], [38, 64, 84, 128, 142]]
    art, css = [], "@keyframes s{50%{transform:scaleX(.62)}}.s{animation:s 3s ease-in-out infinite;transform-box:fill-box}"
    for side, (colour, origin) in enumerate([("live", "right"), ("bad", "left")]):
        css += f".k{side}{{transform-origin:{origin}}}"
        for i, w in enumerate(sizes[side]):
            x = 197 - w if side == 0 else 203
            art.append(rect(x, 106 + i * 24, w, 18, t[colour], r=3,
                            extra=f'class="s k{side}" style="animation-delay:-{(i * 7 + side * 4) % 11 * .3:.1f}s"'))
    return card(t, "nanolob", "C++20", ["Limit order book and matching engine,", "33 ns median add on a laptop"], art, css)


def tinyserve(t):
    full = 262
    short = full * .46 / 3.10
    art = []
    for i, (label, w, value, colour) in enumerate([("static", full, "3.10 s", "dim"), ("continuous", short, "0.46 s", "lead")]):
        y = 128 + i * 52
        art += [text(22, y - 7, f"{label} batching", t["text"], 14), rect(22, y, w, 20, t[colour], r=4, extra=f'class="g g{i}"'),
                text(32 + w, y + 16, value, t["text"], 16, weight=700)]
    art.append(text(22, 222, "p99 first token, 8 req/s, small CPU model", t["dim"], 13))
    css = ("@keyframes g{0%{transform:scaleX(0)}100%{transform:scaleX(1)}}.g{transform-box:fill-box;transform-origin:left}"
           ".g0{animation:g 3.1s linear}.g1{animation:g .46s linear}")
    return card(t, "tinyserve", "Python", ["LLM inference server: paged KV cache,", "continuous batching, speculation"], art, css)


def execlab(t):
    zero, scale = 268, 82
    art = [f'<path d="M{zero} 104V204" stroke="{t["dim"]}"/>']
    rows = [("vs taker TWAP", -2.42, "live"), ("vs passive TWAP", .60, "bad")]
    for i, (label, v, colour) in enumerate(rows):
        y, w = 124 + i * 48, abs(v) * scale
        art += [text(zero - 10 if v > 0 else zero + 10, y + 16, label, t["text"], 14, "end" if v > 0 else "start"),
                rect(zero if v > 0 else zero - w, y, w, 22, t[colour], r=3, extra=f'class="g g{i}"'),
                text(zero + w + 8 if v > 0 else zero - w - 8, y + 16, f"{v:+.2f}".replace("-", "−"),
                     t["text"], 14, "start" if v > 0 else "end", 700)]
    art.append(text(22, 222, "PPO agent's cost gap in bps, lower is better", t["dim"], 13))
    css = ("@keyframes g{0%{transform:scaleX(0)}}.g{transform-box:fill-box;animation:g 1.4s ease-out both}"
           ".g0{transform-origin:right}.g1{transform-origin:left;animation-delay:1.6s}")
    return card(t, "execlab", "Python", ["Does RL beat classical trade execution?", "Only until you add a fair baseline"], art, css)


def pitwall(t):
    track = "M70 196C30 196 28 128 74 122C120 116 128 158 168 150C214 140 206 104 262 106C340 108 380 150 346 184C326 204 262 176 214 188C160 200 120 196 70 196Z"
    art = [f'<path d="{track}" fill="none" stroke="{t["line"]}" stroke-width="13"/>',
           f'<path d="{track}" fill="none" stroke="{t["dim"]}" stroke-dasharray="7 9"/>']
    for i, (colour, lap) in enumerate([("lead", 5.6), ("live", 5.9), ("bad", 6.3)]):
        art.append(f'<circle r="7" fill="{t[colour]}" class="moving"><animateMotion dur="{lap}s" begin="-{i * .4}s" '
                   f'repeatCount="indefinite" path="{track}"/></circle>')
    art.append(text(22, 226, "2.47 places mean error on unseen 2025", t["dim"], 13))
    return card(t, "pitwall", "Python", ["F1 strategy optimizer that separates", "tyre wear from fuel burn"], art)


def website(t):
    wave = "M22 160" + "".join(f"L{x} {160 - 34 * math.sin((x - 22) / 26) * math.sin((x - 22) / 113):.1f}" for x in range(26, 380, 4))
    art = [f'<path d="{wave}" fill="none" stroke="{t["lead"]}" stroke-width="3" stroke-linejoin="round" class="w" pathLength="100"/>',
           text(22, 222, "srisailesh.vercel.app", t["text"], 16, weight=700)]
    css = "@keyframes w{0%{stroke-dashoffset:100}60%,100%{stroke-dashoffset:0}}.w{stroke-dasharray:100;animation:w 5s -1.5s ease-in-out infinite}"
    return card(t, "website", "2026", ["Everything else: research, hackathons,", "and how to get in touch"], art, css)


def main():
    ASSETS.mkdir(exist_ok=True)
    write_buttons()
    for mode, t in THEMES.items():
        for draw in (hero, raftkv, nanolob, tinyserve, execlab, pitwall, website):
            (ASSETS / f"{draw.__name__}-{mode}.svg").write_text(draw(t))


if __name__ == "__main__":
    main()
