"""Draw the cluster and keep the README's cluster section in step with it."""

from __future__ import annotations

import math
import re
from pathlib import Path
from urllib.parse import quote

import raft
from theme import THEMES, picture, rect, svg, text

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
REPO = "Hellblazer704/Hellblazer704"
START, END = "<!-- cluster:start -->", "<!-- cluster:end -->"
KEEP = 4  # older drawings kept so a cached README never shows a broken image


def status(c: raft.Cluster) -> str:
    leader = c.leader()
    if c.available():
        return f"n{leader.id} leads term {leader.term}"
    if leader:
        return f"n{leader.id} leads, but has no majority"
    return "no leader, writes stall"


def _ring(c: raft.Cluster, t: dict) -> list[str]:
    cx, cy, radius = 172, 206, 104
    at = {n: (cx + radius * math.sin(2 * math.pi * i / 5), cy - radius * math.cos(2 * math.pi * i / 5))
          for i, n in enumerate(raft.NODES)}
    out, leader = [], c.leader()
    for a in raft.NODES:
        for b in raft.NODES:
            if a < b:
                (x1, y1), (x2, y2) = at[a], at[b]
                out.append(f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{t["line"]}"/>')
    if leader:
        x1, y1 = at[leader.id]
        for i, n in enumerate(p for p in c.live() if p is not leader):
            x2, y2 = at[n.id]
            path = f"M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}"
            out.append(f'<path d="{path}" stroke="{t["lead"]}" stroke-width="2" opacity=".55"/>'
                       f'<circle class="moving" r="5" fill="{t["lead"]}"><animateMotion dur="1.8s" '
                       f'begin="{i * .12:.2f}s" repeatCount="indefinite" path="{path}"/></circle>')
    for n in c.nodes.values():
        x, y = at[n.id]
        if not n.up:
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="31" fill="{t["panel"]}" stroke="{t["bad"]}" '
                       'stroke-width="2" stroke-dasharray="5 5"/>')
            out.append(text(x, y + 1, f"n{n.id}", t["bad"], 18, "middle", 700))
            out.append(text(x, y + 17, "down", t["bad"], 13, "middle"))
            continue
        lead = n is leader
        fill = t["lead"] if lead else t["live"]
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="31" fill="{fill}"/>')
        out.append(text(x, y + (1 if lead else 6), f"n{n.id}", t["ink"], 18, "middle", 700))
        if lead:
            out.append(text(x, y + 17, "leader", t["ink"], 13, "middle", 600))
    return out


def _logs(c: raft.Cluster, t: dict) -> list[str]:
    x0, y0, cell, step, cols = 404, 104, 44, 46, 9
    longest = max(len(n.log) for n in c.nodes.values())
    first = max(0, longest - cols)
    leader = c.leader()
    out = [text(x0 - 44, 80, "replicated logs", t["dim"], 15)]
    for row, n in enumerate(c.nodes.values()):
        y = y0 + row * step
        colour = t["bad"] if not n.up else t["lead"] if n is leader else t["text"]
        out.append(text(x0 - 44, y + 23, f"n{n.id}", colour, 16, weight=700))
        for col in range(cols):
            x, i = x0 + col * (cell + 3), first + col
            if i >= len(n.log):
                out.append(rect(x, y, cell, 34, stroke=t["line"], r=5, extra='stroke-dasharray="2 4"'))
                continue
            term, number, _ = n.log[i]
            done = n.up and i < n.commit
            faded = "" if n.up else 'opacity=".45"'
            out.append(rect(x, y, cell, 34, t["soft"] if done else t["panel"],
                            t["live"] if done else t["dim"], 5, faded))
            label = f"#{number}" if number else f"t{term}"
            out.append(text(x + cell / 2, y + 22, label, t["text"] if number else t["dim"],
                            14 if len(label) < 5 else 11, "middle", 600 if number else 400, extra=faded))
    for x, label in ((x0 - 44, "#n = write"), (x0 + 56, "tn = new leader, term n"), (x0 + 256, "green = committed")):
        out.append(text(x, 354, label, t["dim"], 13))
    return out


def cluster_svg(c: raft.Cluster, t: dict) -> str:
    good = c.available()
    body = [rect(1, 1, 838, 458, t["panel"], t["line"], 12),
            f'<circle class="beat" cx="34" cy="37" r="7" fill="{t["live"] if good else t["bad"]}"/>',
            text(52, 43, status(c), t["text"], 20, weight=700),
            text(812, 43, f"{len(c.acked)} committed, {len(c.lost())} lost", t["text"], 17, "end", 600)]
    body += _ring(c, t) + _logs(c, t)
    body.append(f'<path d="M24 374H816" stroke="{t["line"]}"/>')
    for i, (_, who, what) in enumerate(c.history[:3]):
        line = f"@{who}: {what}"
        line = line if len(line) <= 88 else line[:87] + "…"
        body.append(text(28, 398 + i * 23, line, t["text"] if i == 0 else t["dim"], 14))
    if not c.history:
        body.append(text(28, 398, "No moves yet. Crash the leader and see who takes over.", t["text"], 14))
    css = "@keyframes b{50%{opacity:.35}}.beat{animation:b 1.8s ease-in-out infinite}"
    return svg(840, 460, f"Raft cluster: {status(c)}", body, css)


def button_svg(label: str, colour: str, t: dict) -> str:
    return svg(130, 40, label, [rect(1, 1, 128, 38, t["panel"], t[colour], 8, 'stroke-width="1.5"'),
                                text(65, 25.5, label, t[colour], 15, "middle", 700)])


def write_buttons() -> None:
    for mode, t in THEMES.items():
        for n in raft.NODES:
            (ASSETS / f"crash-{n}-{mode}.svg").write_text(button_svg(f"crash n{n}", "bad", t))
            (ASSETS / f"restart-{n}-{mode}.svg").write_text(button_svg(f"restart n{n}", "live", t))
        (ASSETS / f"write-{mode}.svg").write_text(button_svg("send write", "lead", t))


def _button(name: str, title: str, alt: str) -> str:
    body = "Press the green button below without changing the title. The cluster on the profile updates in about a minute."
    url = f"https://github.com/{REPO}/issues/new?title={quote(title, safe='')}&amp;body={quote(body, safe='')}"
    return f'<a href="{url}">{picture(name, alt, 130)}</a>'


def readme_section(c: raft.Cluster) -> str:
    buttons = [_button(f"crash-{n.id}", f"raft|crash|{n.id}", f"Crash n{n.id}") if n.up else
               _button(f"restart-{n.id}", f"raft|restart|{n.id}", f"Restart n{n.id}")
               for n in c.nodes.values()]
    write = _button("write", "raft|write", "Send a write")
    s = c.stats
    people = len(c.players)
    count = f"{people} {'person has' if people == 1 else 'people have'} played" if people else "Nobody has played yet"
    tally = ", ".join(f"{s[many]} {one if s[many] == 1 else many}"
                      for one, many in (("crash", "crashes"), ("election", "elections")))
    return "\n".join([
        START, picture(f"cluster-{c.step}", f"Raft cluster: {status(c)}", "100%"), "",
        "\n".join(buttons), "<br>", write, "",
        f"<sub>{count}. So far: {tally}.</sub>", END])


def write_all(c: raft.Cluster) -> None:
    ASSETS.mkdir(exist_ok=True)
    for mode, t in THEMES.items():
        (ASSETS / f"cluster-{c.step}-{mode}.svg").write_text(cluster_svg(c, t))
    for old in ASSETS.glob("cluster-*-*.svg"):
        if not c.step - KEEP < int(old.name.split("-")[1]) <= c.step:
            old.unlink()
    readme = ROOT / "README.md"
    page = readme.read_text()
    pattern = re.escape(START) + ".*?" + re.escape(END)
    page, count = re.subn(pattern, lambda _: readme_section(c), page, flags=re.S)
    if count != 1:
        raise SystemExit("README.md needs exactly one cluster section")
    readme.write_text(page)
