"""Draw the static artwork (banner, project cards, buttons) and the project grid.

Run `python src/art.py` after changing a project's numbers. Every figure here
is copied from the README or benchmark report of the project it describes.
"""

from __future__ import annotations

import math
import random
import re

from draw import ASSETS, ROOT, write_buttons
from theme import SANS, T, image, panel, plate, rect, svg, text

SESSION = [
    ("batchleak hf uw-madison/yoso-4096", "batchleak: YOSO attention in Transformers 5.27.1 ignores padding"),
    ("lock-whatif report", "lock-whatif: 5.0% mean error across 90 random programs"),
    ("fasterif rank examples/shop.json.gz", "fasterif: 5.9% mean p99 error for a busy synthetic service"),
    ("python -m tinyserve.bench.sweep_pareto --rates 8", "tinyserve: p99 time to first token 3.10 s -> 0.46 s"),
]


# The name is drawn as strokes on a 40 x 64 grid, so it looks the same on every
# computer without needing a font.
LETTERS = {
    "S": "M40 0H8L0 8V25L7 32H33L40 39V56L32 64H0",
    "R": "M0 64V0H32L40 8V26L32 34H0M20 34L40 64",
    "I": "M0 0V64",
    "A": "M0 64V10L10 0H30L40 10V64M0 38H40",
    "L": "M0 0V56L8 64H40",
    "E": "M40 0H0V64H40M0 32H32",
    "H": "M0 0V64M40 0V64M0 32H40",
}


def lettering(word):
    x, out = 0, []
    for ch in word:
        out.append(f'<path transform="translate({x} 0)" d="{LETTERS[ch]}"/>')
        x += 22 if ch == "I" else 62
    return "".join(out)


def skyline(t):
    rng = random.Random(77)
    out = ['<clipPath id="sky"><path d="M18 0H840V238H0V18Z"/></clipPath><linearGradient id="dusk" x2="0" y2="1">'
           '<stop stop-color="#090518"/><stop offset=".4" stop-color="#3a0f66"/><stop offset=".78" stop-color="#d81b72"/>'
           '</linearGradient><g clip-path="url(#sky)">', rect(0, 0, 840, 240, "url(#dusk)")]
    for layer, (shade, low, high) in enumerate([("#1d0c42", 70, 128), ("#0b0620", 28, 92)]):
        x = -8
        while x < 840:
            w, h = rng.randint(30, 66), rng.randint(low, high)
            out.append(rect(x, 240 - h, w, h, shade))
            if rng.random() < .35:
                out.append(f'<path d="M{x + w / 2:g} {240 - h}v-18" stroke="{shade}" stroke-width="3"/>')
            for wx in range(x + 7, x + w - 7, 10):
                for wy in range(240 - h + 9, 234, 13):
                    if rng.random() < (.2 if layer == 0 else .32):
                        colour = rng.choice([t["live"], t["live"], t["lead"], t["bad"]])
                        blink = f'class="lit" style="animation-delay:-{rng.random() * 7:.1f}s"' if rng.random() < .2 else ""
                        out.append(rect(wx, wy, 4, 6, colour, extra=f'opacity="{.5 if layer == 0 else .85}" {blink}'))
            x += w + rng.randint(-4, 5)
    for i in range(34):
        x, y = rng.randint(0, 860), rng.randint(-60, 200)
        out.append(f'<path class="rain moving" style="animation-delay:-{rng.random() * 1.6:.2f}s" '
                   f'd="M{x} {y}l-7 26" stroke="{t["live"]}" stroke-opacity=".38"/>')
    return "".join(out) + "</g>"


def hero(t):
    total = 18
    name = lettering("SRISAILESH")
    frame = 'transform="translate(70 40) scale(1.33)" fill="none" stroke-width="11" stroke-linejoin="bevel"'
    css = ["@keyframes ga{0%,91%,100%{transform:translate(0,0)}92%{transform:translate(-9px,2px)}94%{transform:translate(6px,-2px)}96%{transform:translate(-4px,0)}}"
           "@keyframes gb{0%,91%,100%{transform:translate(0,0)}92%{transform:translate(8px,-2px)}94%{transform:translate(-7px,2px)}96%{transform:translate(5px,0)}}"
           ".ga{animation:ga 6s steps(1) infinite}.gb{animation:gb 6s steps(1) infinite}"
           "@keyframes lit{45%{opacity:.1}}.lit{animation:lit 7s steps(2) infinite}"
           "@keyframes rain{from{transform:translate(14px,-52px)}to{transform:translate(-22px,82px)}}.rain{animation:rain 1.6s linear infinite}"]
    body = [skyline(t),
            f'<g class="ga"><g {frame} stroke="{t["live"]}"><g transform="translate(-3.5 2)">{name}</g></g></g>',
            f'<g class="gb"><g {frame} stroke="{t["bad"]}"><g transform="translate(3.5 -1)">{name}</g></g></g>',
            f'<g {frame} stroke="{t["lead"]}">{name}</g>',
            plate(46, 158, 748, 36, t["lead"], "none", 12),
            text(420, 182, "I build systems and ML infrastructure from scratch, then try to break them.",
                 t["ink"], 19, "middle", 700, SANS, 'textLength="704" lengthAdjust="spacingAndGlyphs"'),
            panel(3, 252, 834, 290, t["bad"])]
    for i, (cmd, out) in enumerate(SESSION):
        y = 294 + i * 64
        a = i * 22
        b, c = a + 10, a + 12
        css.append(f"@keyframes t{i}{{0%,{a}%{{width:0}}{b}%,97%{{width:800px}}100%{{width:0}}}}"
                   f"@keyframes o{i}{{0%,{b}%{{opacity:0}}{c}%,97%{{opacity:1}}100%{{opacity:0}}}}"
                   f".t{i}{{animation:t{i} {total}s -1.7s steps(60) infinite}}.o{i}{{animation:o{i} {total}s -1.7s infinite}}")
        body.append(f'<clipPath id="c{i}"><rect class="t{i}" x="20" y="{y - 22}" width="800" height="32"/></clipPath>')
        body.append(f'<g clip-path="url(#c{i})">{text(28, y, ">", t["bad"], 18, weight=700)}'
                    f'{text(48, y, cmd, t["lead"], 18, weight=700)}</g>')
        body.append(f'<g class="o{i}">{text(48, y + 26, out, t["live"], 17)}</g>')
    return svg(840, 546, "Srisailesh. I build systems and ML infrastructure from scratch, then try to break them.",
               body, "".join(css))


def heading(label, colour):
    width = len(label) * 15 + 44
    return svg(840, 50, label, [
        plate(2, 6, width, 38, T[colour], "none", 12), text(22, 33, label.upper(), T["ink"], 22, weight=800,
                                                            extra=f'textLength="{len(label) * 14.5:g}" lengthAdjust="spacingAndGlyphs"'),
        f'<path d="M{width + 14} 25H800l12 12H838" fill="none" stroke="{T[colour]}" stroke-width="2"/>',
        *(rect(width + 14 + i * 14, 32, 8, 5, T[colour], extra='opacity=".7"') for i in range(5))])


HEADINGS = [("cluster", "Make this cluster lose a write", "bad"), ("bugs", "Bugs worth reading about", "live")]


def card(t, name, lang, line, art, css=""):
    position = next(i for _, _, group in GROUPS for i, (draw, _) in enumerate(group) if slug(draw) == name)
    accent = t[("lead", "live", "bad")[position % 3]]
    tab = len(lang) * 9.6 + 26
    body = [panel(3, 3, 394, 234, accent), text(24, 42, name.upper(), accent, 25, weight=800, extra='filter="url(#glow)"'),
            plate(382 - tab, 20, tab, 26, accent, "none", 8), text(382 - tab / 2, 38, lang, t["ink"], 15, "middle", 700)]
    body += [text(24, 68 + i * 21, part, t["text"], 16, font=SANS) for i, part in enumerate(line)]
    return svg(400, 240, f"{name}: {' '.join(line)}", body + art, css)


def raftkv(t):
    art = []
    for row in range(3):
        y = 108 + row * 40
        for col in range(8):
            art.append(plate(22 + col * 45, y, 40, 30, t["soft"], t["live"], 7, f'class="e r{row}c{col}"'))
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
            art.append(rect(x, 106 + i * 24, w, 18, t[colour],
                            extra=f'class="s k{side}" style="animation-delay:-{(i * 7 + side * 4) % 11 * .3:.1f}s"'))
    return card(t, "nanolob", "C++20", ["Limit order book and matching engine,", "33 ns median add on a laptop"], art, css)


def two_bars(t, rows, caption):
    """Two labelled bars on one scale: (label, value, shown as, colour)."""
    art, longest = [], max(value for _, value, _, _ in rows)
    for i, (label, value, shown, colour) in enumerate(rows):
        y, w = 128 + i * 52, 262 * value / longest
        art += [text(24, y - 7, label, t["text"], 14), rect(24, y, w, 20, t[colour], extra=f'class="g g{i}"'),
                text(34 + w, y + 16, shown, t["text"], 16, weight=700)]
    return [*art, text(24, 222, caption, t["dim"], 13)]


GROW = "@keyframes g{0%{transform:scaleX(0)}100%{transform:scaleX(1)}}.g{transform-box:fill-box;transform-origin:left}"


def tinyserve(t):
    art = two_bars(t, [("static batching", 3.10, "3.10 s", "bad"), ("continuous batching", .46, "0.46 s", "lead")],
                   "p99 first token, 8 req/s, small CPU model")
    return card(t, "tinyserve", "Python", ["LLM inference server: paged KV cache,", "continuous batching, speculation"], art,
                GROW + ".g0{animation:g 3.1s linear}.g1{animation:g .46s linear}")


def fasterif(t):
    art = two_bars(t, [("p99 error, ignoring queues", 49.5, "49.5%", "live"), ("p99 error, fasterif", 5.9, "5.9%", "lead")],
                   "busy synthetic service; others no better")
    return card(t, "fasterif", "Go", ["Predicts p50 and p99 if one service were", "faster, from traces you already have"], art,
                GROW + ".g{animation:g 1.4s ease-out}")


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
    art = [f'<path d="{track}" fill="none" stroke="{t["line"]}" stroke-width="15"/>',
           f'<path d="{track}" fill="none" stroke="{t["dim"]}" stroke-dasharray="7 9"/>']
    for i, (colour, lap) in enumerate([("lead", 5.6), ("live", 5.9), ("bad", 6.3)]):
        art.append(f'<circle r="7" fill="{t[colour]}" class="moving"><animateMotion dur="{lap}s" begin="-{i * .4}s" '
                   f'repeatCount="indefinite" path="{track}"/></circle>')
    art.append(text(22, 226, "2.47 places mean error on unseen 2025", t["dim"], 13))
    return card(t, "pitwall", "Python", ["F1 strategy optimizer that separates", "tyre wear from fuel burn"], art)


def batchleak(t):
    art = []
    for i in range(8):
        pad = i > 4
        x, colour = 24 + i * 44, t["bad"] if pad else t["live"]
        art.append(plate(x, 128, 38, 30, t["panel"] if pad else t["soft"], colour, 7,
                         'stroke-dasharray="4 3"' if pad else 'class="hit"' if i == 2 else ""))
        art.append(text(x + 19, 148, "pad" if pad else f"x{i + 1}", colour if pad else t["text"], 13, "middle", 600))
    leak = "M307 126C290 100 160 100 131 122"
    art += [f'<path d="{leak}" fill="none" stroke="{t["bad"]}" stroke-width="2" stroke-dasharray="6 5" class="leak"/>',
            f'<path d="M126 114L130 124L139 118" fill="none" stroke="{t["bad"]}" stroke-width="2"/>',
            plate(24, 174, 346, 28, t["lead"], "none", 8),
            text(36, 193, "enters at modeling_yoso.py:111", t["ink"], 15, weight=700),
            text(24, 224, "6 of 20 trained checkpoints let padding in", t["dim"], 13)]
    css = ("@keyframes leak{to{stroke-dashoffset:-22}}.leak{animation:leak 1s linear infinite}"
           "@keyframes hit{50%{fill:#ff2e74}}.hit{animation:hit 2s ease-in-out infinite}")
    return card(t, "batchleak", "Python", ["Finds the line of PyTorch code that lets", "padding or batch neighbours leak in"], art, css)


def lock_whatif(t):
    art = two_bars(t, [("error, estimate on paper", 14.8, "14.8%", "bad"), ("error, lock-whatif", 5.0, "5.0%", "lead")],
                   "mean of 90 random programs, worst was 34.9%")
    return card(t, "lock-whatif", "C++20", ["Predicts how much faster a program gets", "if you fix one lock, before you fix it"], art,
                GROW + ".g{animation:g 1.4s ease-out}")


def need_vector_index(t):
    # Two real cases from the README, both with a 1 ms limit.
    cases = [("500k image vectors, 1 ms limit", "YES", "an HNSW graph", "bad"),
             ("120k texts with filters, 1 ms limit", "NO", "a binary scan", "live")]
    art = []
    for i, (question, answer, pick, colour) in enumerate(cases):
        y = 121 + i * 48
        art += [text(24, y, question, t["text"], 14), plate(24, y + 7, 62, 26, t[colour], "none", 7, f'class="a a{i}"'),
                text(55, y + 25, answer, t["ink"], 15, "middle", 800), text(98, y + 25, f"use {pick}", t[colour], 15, weight=700)]
    art.append(text(24, 226, "28 of 30 answers right; always no gets 25", t["dim"], 13))
    css = "@keyframes a{50%{opacity:.55}}.a{animation:a 3s ease-in-out infinite}.a1{animation-delay:-1.5s}"
    return card(t, "need-vector-index", "Python", ["Do your embeddings need an index at all?", "Names the cheapest option on your data"], art, css)


def label_more(t):
    # The README's demo: the advice, its odds, and the gain measured later.
    cases = [("bank questions, goal of 87.8%", "LABEL MORE", "97% odds, gained 5.8", "live"),
             ("telescope events, goal of 80.4%", "STOP", "6% odds, gained 0.0", "bad")]
    art = []
    for i, (question, answer, outcome, colour) in enumerate(cases):
        y = 121 + i * 48
        art += [text(24, y, question, t["text"], 14), plate(24, y + 7, 116, 26, t[colour], "none", 7, f'class="a a{i}"'),
                text(82, y + 25, answer, t["ink"], 15, "middle", 800), text(152, y + 25, outcome, t[colour], 15, weight=700)]
    art.append(text(24, 226, "answers about half, wrong on 5-6% of them", t["dim"], 13))
    css = "@keyframes a{50%{opacity:.55}}.a{animation:a 3s ease-in-out infinite}.a1{animation-delay:-1.5s}"
    return card(t, "label-more", "Python", ["Would more labelled data help your model?", "Answers with odds, or says it can't tell"], art, css)


def stale_reads(t):
    art = two_bars(t, [("error, table written within the lag", 25.6, "25.6 pts", "live"), ("error, stale-reads", 1.2, "1.2 pts", "lead")],
                   "whole app, 18 runs, 4 apps; worst 4.9 pts")
    return card(t, "stale-reads", "Go", ["How many reads could use a replica, and", "how many would return old data?"], art,
                GROW + ".g{animation:g 1.4s ease-out}")


def gogc_whatif(t):
    art = two_bars(t, [("memory error, rule of thumb", 43, "43%", "live"), ("memory error, gogc-whatif", 15, "15%", "lead")],
                   "4 unseen programs; GC CPU a tie, 21% each")
    return card(t, "gogc-whatif", "Go", ["Record a Go program once, predict its", "memory at other GOGC and GOMEMLIMIT"], art,
                GROW + ".g{animation:g 1.4s ease-out}")


def three_bars(t, rows, captions, width=180):
    """Three bars with their labels on the left: (label, value, shown as, colour)."""
    art, longest = [], max(value for _, value, _, _ in rows)
    for i, (label, value, shown, colour) in enumerate(rows):
        y, w = 108 + i * 30, width * value / longest
        art += [text(24, y + 15, label, t["text"], 14), rect(134, y, w, 20, t[colour], extra=f'class="g g{i}"'),
                text(144 + w, y + 16, shown, t["text"], 16, weight=700)]
    return art + [text(24, 210 + i * 16, caption, t["dim"], 13) for i, caption in enumerate(captions)]


def late_labels(t):
    # The README's opening example: Criteo ads, the newest day as seen on day 30.
    art = three_bars(t, [("shown so far", 3.9, "3.9%", "bad"), ("estimate", 8.5, "8.5%", "lead"), ("in the end", 8.6, "8.6%", "live")],
                     ["ad conversion rate; tested on ads, city", "requests and loans, not on fraud data"])
    return card(t, "late-labels", "Python", ["What recent rates, precision and recall", "become once the late labels arrive"], art,
                GROW + ".g{animation:g 1.4s ease-out}")


def ratelimit_backtest(t):
    # docs/findings.md, "Slow responses": the limit where the combined log did worst.
    art = three_bars(t, [("real nginx", 43.2, "43.2%", "live"), ("log with ms", 43.2, "43.2%", "lead"), ("plain log", 39.7, "39.7%", "bad")],
                     ["requests blocked, worst of 3 limits tried;", "ms log also needs request durations"])
    return card(t, "ratelimit-backtest", "TS", ["Replays your access logs to show which", "real users a rate limit would block"], art,
                GROW + ".g{animation:g 1.4s ease-out}")


def sweep_regret(t):
    # The README's table for the 29 sweeps kept aside for testing.
    art = three_bars(t, [("default", 26, "26%, saves 73%", "bad"), ("suggestion", 5.6, "5.6%, saves 43%", "lead"),
                         ("fixed rule", 3.7, "3.7%, saves 35%", "live")],
                     ["bar: best run lost, mean of 29 sweeps;", "default is Optuna's; one sweep can differ"], 95)
    return card(t, "sweep-regret", "Python", ["Would early stopping have killed the", "best run of your last sweep?"], art,
                GROW + ".g{animation:g 1.4s ease-out}")


def crash_dedupe(t):
    art = two_bars(t, [("whole trace (4.2% hidden)", 76.4, "76.4%", "bad"), ("top 3 frames (5.4% hidden)", 33.9, "33.9%", "live")],
                   "crashes split off their bug, injected faults")
    return card(t, "crash-dedupe", "Python", ["Groups Python, Java and JavaScript", "stack traces into distinct bugs"], art,
                GROW + ".g{animation:g 1.4s ease-out}")


def pool_rightsize(t):
    art = two_bars(t, [("5 connections, usual formula", 69, "69%", "bad"), ("32 connections, its advice", 0, "no timeouts", "live")],
                   "timeouts in a test with 20 ms idle holds")
    return card(t, "pool-rightsize", "Java", ["Predicts how many database connections", "your app needs from its own traffic"], art,
                GROW + ".g{animation:g 1.4s ease-out}")


def redis_rightsize(t):
    # Predicted allkeys-lru hit rate at each memory size, from the README's example.
    curve = [(2.5, 29.45), (2.7, 33.04), (3.2, 37.16), (3.7, 41.28), (4.6, 45.30), (5.8, 49.53), (7.5, 53.68),
             (10.0, 58.08), (13.6, 62.30), (18.7, 67.27), (26.0, 71.79), (36.4, 76.20)]
    at = [(30 + 330 * math.log(mb / 2.5) / math.log(36.4 / 2.5), 198 - (hit - 29.45) * 1.7) for mb, hit in curve]
    line = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in at)
    x, y = at[-1]
    art = [f'<path d="M24 204H372" stroke="{t["line"]}" stroke-width="2"/>',
           f'<path d="{line}" fill="none" stroke="{t["live"]}" stroke-width="3" pathLength="100" class="c" filter="url(#glow)"/>',
           f'<path d="M{x:.1f} {y:.1f}V204" stroke="{t["lead"]}" stroke-width="2" stroke-dasharray="4 4"/>',
           f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{t["lead"]}" class="p"/>',
           text(x - 12, 188, "36 MB is enough", t["lead"], 14, "end", 700),
           text(24, 146, "2.5 MB: 29%", t["text"], 13), text(x - 14, 116, "76% hit rate", t["text"], 13, "end"),
           text(24, 224, "0.23-point mean error, sizing down only", t["dim"], 13)]
    css = ("@keyframes c{0%{stroke-dashoffset:100}60%,100%{stroke-dashoffset:0}}.c{stroke-dasharray:100;animation:c 6s -2s ease-out infinite}"
           "@keyframes p{50%{opacity:.4}}.p{animation:p 2s ease-in-out infinite}")
    return card(t, "redis-rightsize", "Go", ["Predicts your Redis hit rate at every", "memory size from a minute of traffic"], art, css)


def slug(draw):
    return draw.__name__.replace("_", "-")


# The project grid, in page order. A new project needs a drawing function above,
# an accent colour, and a line here.
# One headed section per group, so a new project is one more line in its group.
GROUPS = [
    ("systems", ("Backend and performance", "lead"), [
        (lock_whatif, "predicts how much faster a Linux program gets if one lock is fixed"),
        (fasterif, "predicts latency if one service were faster, from OpenTelemetry or Jaeger traces"),
        (stale_reads, "predicts how many PostgreSQL reads could move to a replica and how many would be stale"),
        (pool_rightsize, "predicts how many database connections a Java app needs"),
        (redis_rightsize, "predicts a Redis cache's hit rate at every memory size"),
        (gogc_whatif, "predicts a Go program's memory and GC CPU at other GOGC and GOMEMLIMIT settings"),
        (ratelimit_backtest, "replays access logs to show which real users a rate limit would block"),
        (crash_dedupe, "groups stack traces into distinct bugs"),
    ]),
    ("ml", ("Machine learning and data", "live"), [
        (batchleak, "finds the PyTorch line that makes a model's answer depend on its padding or batch"),
        (need_vector_index, "tells you whether your embeddings need a vector index at all"),
        (label_more, "tells you whether more labelled data would help your model, with odds"),
        (late_labels, "estimates recent rates, precision and recall before all the labels have arrived"),
        (sweep_regret, "replays a finished hyperparameter sweep to show whether early stopping would have lost the best run"),
    ]),
    ("scratch", ("Built from scratch", "bad"), [
        (raftkv, "a linearizable key-value store in Go"),
        (nanolob, "a C++20 matching engine"),
        (tinyserve, "an LLM inference server"),
        (execlab, "a trade execution research lab"),
        (pitwall, "a Formula 1 strategy optimizer"),
    ]),
]
START, END = "<!-- projects:start -->", "<!-- projects:end -->"


def grid():
    lines = [START]
    for name, (label, _), group in GROUPS:
        lines += [f'<h2>{image(f"heading-{name}", label, "100%")}</h2>', ""]
        lines += [f'<a href="https://github.com/Hellblazer704/{slug(draw)}">'
                  f'{image(slug(draw), f"{slug(draw)}: {about}", 276)}</a>' for draw, about in group]
        lines.append("")
    return "\n".join([*lines, END])


def main():
    ASSETS.mkdir(exist_ok=True)
    write_buttons()
    for draw in (hero, *(draw for _, _, group in GROUPS for draw, _ in group)):
        (ASSETS / f"{slug(draw)}.svg").write_text(draw(T))
    for name, label, colour in [*HEADINGS, *((name, *title) for name, title, _ in GROUPS)]:
        (ASSETS / f"heading-{name}.svg").write_text(heading(label, colour))
    readme = ROOT / "README.md"
    page, count = re.subn(re.escape(START) + ".*?" + re.escape(END), lambda _: grid(), readme.read_text(), flags=re.S)
    if count != 1:
        raise SystemExit("README.md needs exactly one projects section")
    readme.write_text(page)


if __name__ == "__main__":
    main()
