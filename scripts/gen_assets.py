#!/usr/bin/env python3
"""Generates the animated SVG cards used in README.md.

Edit the TEXT constants below and run:  python3 scripts/gen_assets.py
Output goes to assets/. All animation is SMIL, so it plays inside GitHub's <img>.
Every animation runs on one shared cycle (dur = CYCLE, repeat forever), timed
with keyTimes, so the cards loop cleanly without state leaking between cycles.
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)

MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
C = dict(
    bg="#0b0f14", panel="#111822", border="#1f2a37", text="#e6edf3",
    dim="#7d8590", green="#3fb950", blue="#58a6ff", amber="#d29922",
    purple="#bc8cff", red="#f85149", grey="#30363d",
)
CW = 0.6  # monospace advance width, in em (textLength keeps it exact)


def kt(times, cycle):
    return ";".join(f"{min(max(t / cycle, 0), 1):.4f}" for t in times)


def reveal(at, cycle, until=None):
    """Discrete opacity 0 -> 1 at `at` seconds (optionally back to 0 at `until`)."""
    times, vals = [0, at], ["0", "1"]
    if until is not None:
        times.append(until)
        vals.append("0")
    return (f'<animate attributeName="opacity" calcMode="discrete" dur="{cycle}s" '
            f'repeatCount="indefinite" keyTimes="{kt(times, cycle)}" values="{";".join(vals)}"/>')


def text(x, y, s, fs, fill, weight="normal", extra=""):
    w = len(s) * fs * CW
    return (f'<text x="{x}" y="{y}" font-size="{fs}" fill="{fill}" font-weight="{weight}" '
            f'textLength="{w:.1f}" lengthAdjust="spacingAndGlyphs" {extra}>{escape(s)}</text>')


def typed(uid, x, y, s, fs, fill, start, cycle, per_char=0.07):
    """Text that types itself out, char by char, starting at `start` seconds."""
    cw = fs * CW
    times = [0] + [start + per_char * (i + 1) for i in range(len(s))]
    widths = [0] + [cw * (i + 1) + 1 for i in range(len(s))]
    anim = (f'<animate attributeName="width" calcMode="discrete" dur="{cycle}s" repeatCount="indefinite" '
            f'keyTimes="{kt(times, cycle)}" values="{";".join(f"{w:.1f}" for w in widths)}"/>')
    clip = (f'<clipPath id="{uid}"><rect x="{x - 1}" y="{y - fs * 1.1:.1f}" height="{fs * 1.5:.1f}" '
            f'width="0">{anim}</rect></clipPath>')
    return clip + f'<g clip-path="url(#{uid})">{text(x, y, s, fs, fill)}</g>', start + per_char * len(s)


def window(w, h, title, right=""):
    dots = "".join(f'<circle cx="{20 + i * 18}" cy="17" r="5.5" fill="{c}"/>'
                   for i, c in enumerate(["#ff5f57", "#febc2e", "#28c840"]))
    return (f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="{C["bg"]}" stroke="{C["border"]}"/>'
            f'<path d="M0.5 34 H{w - 0.5}" stroke="{C["border"]}"/>{dots}'
            f'<text x="{w / 2}" y="22" font-size="12" fill="{C["dim"]}" text-anchor="middle">{escape(title)}</text>'
            + (f'<g>{right}</g>' if right else ""))


def svg(w, h, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(label)}" font-family="{MONO}">{body}</svg>\n')


# ---------------------------------------------------------------- header
def header():
    W, H, CYC = 1000, 270, 16
    fs, x0 = 19, 36
    prompt = "osman@mini-cloud:~$"
    px = x0 + (len(prompt) + 1) * fs * CW
    b = [window(W, H, "osman@mini-cloud — zsh — 100×24")]

    def prompt_at(y):
        return text(x0, y, prompt, fs, C["green"], "bold")

    # 1) whoami
    b.append(prompt_at(76))
    t, end = typed("h1", px, 76, "whoami", fs, C["text"], 0.6, CYC)
    b.append(t)
    b.append(f'<g opacity="0">{reveal(end + 0.35, CYC)}'
             + text(x0, 110, "Osman Yahya Akıncı", 24, C["text"], "bold")
             + text(x0 + 18 * 24 * CW + 14, 110, "· Junior Cloud Architect @ Turkcell CCoE", fs, C["blue"])
             + "</g>")
    # 2) cat now.txt
    t2s = end + 1.1
    b.append(f'<g opacity="0">{reveal(t2s - 0.2, CYC)}{prompt_at(150)}</g>')
    t, end2 = typed("h2", px, 150, "cat ./now.txt", fs, C["text"], t2s, CYC)
    b.append(t)
    items = [("GCP landing zones", C["blue"]), ("LLMs on edge devices", C["purple"]),
             ("6-node mini-cloud", C["amber"]), ("founder @ feast", C["green"])]
    x = x0
    for i, (s, col) in enumerate(items):
        at = end2 + 0.3 + i * 0.35
        b.append(f'<g opacity="0">{reveal(at, CYC)}'
                 f'{text(x, 184, "▸ " + s, 17, col)}</g>')
        x += (len(s) + 2) * 17 * CW + 26
    # 3) idle prompt + blinking cursor
    t3 = end2 + 0.3 + 4 * 0.35 + 0.5
    b.append(f'<g opacity="0">{reveal(t3, CYC)}{prompt_at(226)}'
             f'<rect x="{px}" y="{226 - fs * 0.85:.1f}" width="{fs * CW:.1f}" height="{fs * 1.05:.1f}" fill="{C["text"]}">'
             f'<animate attributeName="opacity" values="1;0" calcMode="discrete" dur="1.05s" repeatCount="indefinite"/></rect></g>')
    foot = "istanbul · ITU computer engineering"
    b.append(text(W - 28 - len(foot) * 13 * CW, 252, foot, 13, C["dim"]))
    return svg(W, H, "".join(b), "Osman Yahya Akıncı — Junior Cloud Architect at Turkcell CCoE")


# ---------------------------------------------------------------- mini-cloud
def minicloud():
    W, H, CYC = 480, 300, 14
    cx, cy, rx, ry = 240, 172, 158, 88
    import math
    angles = [0, 60, 120, 180, 240, 300]
    nodes = [(cx + rx * math.cos(math.radians(a)), cy - ry * math.sin(math.radians(a))) for a in angles]
    join = [1.2 + i * 1.35 for i in range(6)]
    ready = [j + 0.9 for j in join]
    b = [window(W, H, "mini-cloud · bare metal · WIP")]
    # status counter in the title bar (right side)
    for k in range(7):
        col = C["green"] if k == 6 else C["amber"]
        if k == 0:  # visible from the start until the first node is ready
            anim = (f'<animate attributeName="opacity" calcMode="discrete" dur="{CYC}s" '
                    f'repeatCount="indefinite" keyTimes="0;{ready[0] / CYC:.4f}" values="1;0"/>')
        else:
            anim = reveal(ready[k - 1], CYC, ready[k] if k < 6 else None)
        b.append(f'<g opacity="{1 if k == 0 else 0}">{anim}'
                 f'{text(W - 16 - 9 * 11 * CW, 22, f"ready {k}/6", 11, col, "bold")}</g>')
    # links + packets
    for i, (nx, ny) in enumerate(nodes):
        d = f"M{cx} {cy} L{nx:.1f} {ny:.1f}"
        b.append(f'<path id="l{i}" d="{d}" stroke="{C["grey"]}" stroke-width="1.5" stroke-dasharray="4 5"/>')
        b.append(f'<path d="{d}" stroke="{C["green"]}" stroke-width="1.6" stroke-dasharray="4 5" opacity="0">'
                 f'{reveal(ready[i], CYC)}<animate attributeName="stroke-dashoffset" from="18" to="0" dur="0.9s" repeatCount="indefinite"/></path>')
        for p in range(2):
            b.append(f'<circle r="2.6" fill="{C["blue"]}" opacity="0">{reveal(ready[i] + p * 0.4, CYC)}'
                     f'<animateMotion dur="1.6s" begin="{p * 0.8 + i * 0.13:.2f}s" repeatCount="indefinite" '
                     f'keyPoints="{"0;1" if p == 0 else "1;0"}" keyTimes="0;1" calcMode="linear"><mpath href="#l{i}"/></animateMotion></circle>')
    # control plane
    b.append(f'<rect x="{cx - 58}" y="{cy - 24}" width="116" height="48" rx="9" fill="{C["panel"]}" stroke="{C["blue"]}"/>'
             f'<circle cx="{cx}" cy="{cy}" r="30" fill="none" stroke="{C["blue"]}" opacity="0.5">'
             f'<animate attributeName="r" values="26;44" dur="2.4s" repeatCount="indefinite"/>'
             f'<animate attributeName="opacity" values="0.45;0" dur="2.4s" repeatCount="indefinite"/></circle>'
             + text(cx - 13 * 11 * CW / 2, cy - 3, "control plane", 11, C["text"], "bold")
             + text(cx - 10 * 10 * CW / 2, cy + 12, "scheduler", 10, C["dim"]))
    # nodes
    for i, (nx, ny) in enumerate(nodes):
        x, y = nx - 40, ny - 19
        b.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="80" height="38" rx="7" fill="{C["panel"]}" stroke="{C["border"]}">'
                 f'<animate attributeName="stroke" calcMode="discrete" dur="{CYC}s" repeatCount="indefinite" '
                 f'keyTimes="0;{kt([join[i], ready[i]], CYC)}" values="{C["border"]};{C["amber"]};{C["green"]}"/></rect>')
        for r in range(3):
            b.append(f'<rect x="{x + 8:.1f}" y="{y + 8 + r * 8:.1f}" width="26" height="4" rx="1.5" fill="{C["grey"]}"/>')
        b.append(f'<circle cx="{x + 66:.1f}" cy="{y + 12:.1f}" r="3.6" fill="{C["grey"]}">'
                 f'<animate attributeName="fill" calcMode="discrete" dur="{CYC}s" repeatCount="indefinite" '
                 f'keyTimes="0;{kt([join[i], ready[i]], CYC)}" values="{C["grey"]};{C["amber"]};{C["green"]}"/></circle>')
        b.append(f'<circle cx="{x + 66:.1f}" cy="{y + 25:.1f}" r="2.2" fill="{C["blue"]}" opacity="0">{reveal(ready[i], CYC)}'
                 f'<animate attributeName="fill-opacity" values="1;0.15;1" dur="{0.5 + i * 0.13:.2f}s" repeatCount="indefinite"/></circle>')
        b.append(text(x + 40 - 7 * 10 * CW / 2, y + 52, f"node-0{i + 1}", 10, C["dim"]))
    return svg(W, H, "".join(b), "Six bare-metal servers joining a private mini-cloud cluster")


# ---------------------------------------------------------------- edge LLM
def edge_llm():
    W, H, CYC = 480, 300, 12
    b = [window(W, H, "edge-llm · on-device inference")]
    # phone
    b.append(f'<rect x="22" y="48" width="170" height="238" rx="22" fill="{C["panel"]}" stroke="{C["border"]}" stroke-width="2"/>'
             f'<rect x="84" y="56" width="46" height="6" rx="3" fill="{C["border"]}"/>')
    b.append(f'<g opacity="0">{reveal(0.4, CYC)}<rect x="104" y="76" width="76" height="24" rx="10" fill="{C["blue"]}"/>'
             + text(113, 92, "Merhaba!", 11, "#0b0f14", "bold") + "</g>")
    b.append(f'<g opacity="0">{reveal(1.2, CYC)}<rect x="32" y="110" width="150" height="86" rx="10" fill="#1a2330"/></g>')
    lines = ["Merhaba! Ben bu", "cihazda, yerel", "olarak çalışan", "bir modelim."]
    t = 1.5
    for i, s in enumerate(lines):
        el, t = typed(f"e{i}", 42, 130 + i * 17, s, 11, C["text"], t, CYC, per_char=0.06)
        b.append(el)
    gen_end = t
    b.append(f'<g opacity="0">{reveal(gen_end + 0.2, CYC)}'
             + text(36, 214, "62 tok · 32.3 t/s", 10, C["dim"]) + "</g>")
    b.append(text(36, 272, "no gpu · no cloud", 10, C["purple"]))
    # telemetry panel
    X = 214
    b.append(text(X, 66, "LIVE TELEMETRY", 11, C["dim"], "bold"))
    # tokens/s sparkline bars (busy while generating)
    heights = [8, 14, 22, 30, 34, 31, 36, 33, 29, 35, 32, 27, 34, 30]
    base = 150
    for i in range(14):
        h = heights[i]
        idle = 3
        times = [0, 1.5 + i * 0.05, gen_end, gen_end + 0.4]
        hs = [idle, h, h, idle]
        hv = ";".join(str(v) for v in hs)
        yv = ";".join(str(base - v) for v in hs)
        b.append(f'<rect x="{X + i * 17}" y="{base - idle}" width="11" height="{idle}" rx="2" fill="{C["purple"]}">'
                 f'<animate attributeName="height" dur="{CYC}s" repeatCount="indefinite" keyTimes="{kt(times, CYC)};1" values="{hv};{idle}"/>'
                 f'<animate attributeName="y" dur="{CYC}s" repeatCount="indefinite" keyTimes="{kt(times, CYC)};1" values="{yv};{base - idle}"/></rect>')
    b.append(text(X, 168, "tokens/s", 10, C["dim"]))
    # CPU / RAM meters
    for j, (label, full, col) in enumerate([("CPU", 0.9, C["amber"]), ("RAM", 0.35, C["blue"])]):
        y = 190 + j * 24
        w = 200
        b.append(text(X, y + 9, label, 11, C["dim"]))
        b.append(f'<rect x="{X + 36}" y="{y}" width="{w}" height="10" rx="5" fill="{C["grey"]}"/>')
        times = [0, 1.3, 1.9, gen_end, gen_end + 0.6]
        idle = 0.08 if label == "CPU" else 0.3
        ws = [w * idle, w * idle, w * full, w * full, w * idle]
        b.append(f'<rect x="{X + 36}" y="{y}" width="{ws[0]:.0f}" height="10" rx="5" fill="{col}">'
                 f'<animate attributeName="width" dur="{CYC}s" repeatCount="indefinite" keyTimes="{kt(times, CYC)};1" '
                 f'values="{";".join(f"{v:.0f}" for v in ws)};{ws[0]:.0f}"/></rect>')
    # stats
    for k, (val, lab, col) in enumerate([("32.3", "tokens/s", C["text"]), ("0.64s", "TTFT", C["text"]), ("935MB", "RAM", C["text"])]):
        x = X + k * 84
        b.append(f'<g opacity="0.25"><animate attributeName="opacity" calcMode="discrete" dur="{CYC}s" repeatCount="indefinite" '
                 f'keyTimes="0;{kt([gen_end + 0.2], CYC)}" values="0.25;1"/>'
                 + text(x, 262, val, 18, col, "bold") + text(x, 278, lab, 10, C["dim"]) + "</g>")
    return svg(W, H, "".join(b), "A small language model streaming tokens on a CPU-only edge device with live telemetry")


if __name__ == "__main__":
    for name, fn in [("header.svg", header), ("mini-cloud.svg", minicloud), ("edge-llm.svg", edge_llm)]:
        (OUT / name).write_text(fn(), encoding="utf-8")
        print("wrote", OUT / name)
