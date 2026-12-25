#!/usr/bin/env python3
"""Builds every SVG in ../assets. Edit the text below, then run: python3 scripts/build_assets.py

Colour code used everywhere: mint = QA, coral = security, amber = blockchain.
"""
import math, random
from html import escape as esc
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
QA, SEC, CHAIN = "#3df5a7", "#ff6b78", "#ffb84d"
BG, PANEL, LINE, TEXT, MUTED = "#091016", "#0e1820", "#22333f", "#eef6f4", "#9db0b8"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"


def save(name, w, h, body, css="", label=""):
    OUT.mkdir(exist_ok=True)
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(label)}">'
        f"<style>.m{{font-family:{MONO}}}.s{{font-family:{SANS}}}{css}"
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}.cover,.motion{display:none}}</style>"
        f"{body}</svg>\n", encoding="utf-8")


def t(x, y, s, size, fill=TEXT, cls="m", extra=""):
    return f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" fill="{fill}" {extra}>{esc(s)}</text>'


def chip(x, y, s, col, size=17, h=36):
    w = round(len(s) * size * .605 + 44)
    return w, (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{col}" fill-opacity=".09" stroke="{col}" stroke-opacity=".6"/>'
               f'<circle cx="{x+17}" cy="{y+h/2}" r="4" fill="{col}"/>' + t(x + 29, y + h / 2 + size * .35, s, size))


def header():
    W, H = 1200, 400
    rnd = random.Random(22)
    glow = "".join(f'<radialGradient id="g{i}"><stop stop-color="{c}" stop-opacity="{o}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
                   for i, (c, o) in enumerate([(QA, .28), (SEC, .27), (CHAIN, .2)]))
    b = [f'<defs>{glow}<clipPath id="c"><rect width="{W}" height="{H}" rx="22"/></clipPath>'
         f'<linearGradient id="n" gradientUnits="userSpaceOnUse" x1="150" x2="1050" y1="0" y2="0"><stop stop-color="{QA}"/><stop offset=".42" stop-color="#f4fff9"/><stop offset=".62" stop-color="#fff0ea"/><stop offset="1" stop-color="{SEC}"/></linearGradient>'
         f'<linearGradient id="b"><stop stop-color="{QA}" stop-opacity="0"/><stop offset="1" stop-color="{QA}" stop-opacity=".2"/></linearGradient></defs>'
         f'<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{BG}"/>'
         '<ellipse class="d1" cx="190" cy="120" rx="420" ry="260" fill="url(#g0)"/><ellipse class="d2" cx="1010" cy="130" rx="420" ry="260" fill="url(#g1)"/><ellipse cx="600" cy="410" rx="560" ry="150" fill="url(#g2)"/>']
    # network on both sides, kept clear of the name
    for side, (x0, x1, col) in enumerate([(20, 330, QA), (870, 1180, SEC)]):
        pts = []
        while len(pts) < 13:
            p = (rnd.randint(x0, x1), rnd.randint(22, 292))
            if 108 < p[1] < 262 and 110 < p[0] < 1090:
                continue
            if all(math.dist(p, q) > 46 for q in pts):
                pts.append(p)
        edges = {tuple(sorted((p, q))) for p in pts for q in sorted(pts, key=lambda q: math.dist(p, q))[1:3]}
        edges = sorted(edges)
        for (a, c) in edges:
            b.append(f'<path d="M{a[0]} {a[1]}L{c[0]} {c[1]}" stroke="{col}" stroke-opacity=".28"/>')
        for i, (a, c) in enumerate(edges[::2]):
            b.append(f'<circle class="motion" r="3" fill="#fff"><animateMotion dur="{2.4+i*.35:.2f}s" repeatCount="indefinite" path="M{a[0]} {a[1]}L{c[0]} {c[1]}"/></circle>')
        for i, p in enumerate(pts):
            b.append(f'<circle class="node" style="animation-delay:{i*.37:.2f}s" cx="{p[0]}" cy="{p[1]}" r="{rnd.choice([4,5,6])}" fill="{col}"/>')
    b.append('<g class="beam motion"><rect x="-160" width="160" height="400" fill="url(#b)"/><rect width="2" height="400" fill="' + QA + '" opacity=".75"/></g>')
    b.append(t(600, 104, "Hi, I'm", 27, MUTED, "s", 'text-anchor="middle"'))
    b.append(t(600, 190, "Ravindu Shashiranga", 86, "url(#n)", "s", 'text-anchor="middle" font-weight="800" letter-spacing="-2" textLength="830" lengthAdjust="spacingAndGlyphs"'))
    x = 206
    for i, (s, col) in enumerate([("QA Engineer", QA), ("Penetration Testing", SEC), ("Blockchain Security", CHAIN)]):
        w = len(s) * 22 * .605
        b.append(f'<g class="role" style="animation-delay:{i*2}s"><circle cx="{x}" cy="243" r="6" fill="{col}"/>' + t(x + 18, 250, s, 22) + "</g>")
        x += w + 78
    # chain of blocks
    for i in range(9):
        x = 14 + i * 132
        if i < 8:
            b.append(f'<path d="M{x+104} 340h28" stroke="{CHAIN}" stroke-opacity=".6" stroke-width="3" stroke-dasharray="6 5"/>')
        b.append(f'<g class="blk" style="animation-delay:{i*.45:.2f}s"><rect x="{x}" y="315" width="104" height="50" rx="8" fill="{CHAIN}" fill-opacity=".1" stroke="{CHAIN}"/>' + t(x + 52, 346, "0x" + "".join(rnd.choice("0123456789abcdef") for _ in range(4)), 18, CHAIN, "m", 'text-anchor="middle"') + "</g>")
    b.append(f'</g><rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" rx="22" fill="none" stroke="{LINE}" stroke-width="1.5"/>')
    save("header.svg", W, H, "".join(b), """
.node{animation:n 4s ease-in-out infinite}@keyframes n{50%{opacity:.3}}
.beam{animation:b 7s linear infinite}@keyframes b{from{transform:translateX(0)}to{transform:translateX(1380px)}}
.role{animation:r 6s ease-in-out infinite}@keyframes r{0%,33%{opacity:1}42%,92%{opacity:.62}}
.blk{opacity:.5;animation:k 4.6s ease-in-out infinite}@keyframes k{0%,30%,100%{opacity:.38}12%{opacity:1}}
.d1{animation:d 11s ease-in-out infinite alternate}.d2{animation:d 14s ease-in-out infinite alternate-reverse}@keyframes d{to{transform:translate(50px,26px)}}""",
         "Ravindu Shashiranga: QA Engineer, Penetration Testing, Blockchain Security")


def button(name, label, col, solid=False):
    w, h = 390, 76
    fg = "#08110f" if solid else TEXT
    save(name, w, h, f'<defs><linearGradient id="s"><stop stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".45"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><clipPath id="c"><rect x="4" y="8" width="382" height="60" rx="12"/></clipPath></defs>'
         f'<rect x="4" y="8" width="382" height="60" rx="12" fill="{col if solid else PANEL}" stroke="{col}" stroke-width="2"/>'
         f'<g clip-path="url(#c)"><rect class="sh motion" x="-120" y="8" width="110" height="60" fill="url(#s)"/></g>'
         + t(30, 46, label, 23, fg, "s", 'font-weight="700"')
         + f'<path class="ar" d="M330 38h24m-9-9 9 9-9 9" fill="none" stroke="{fg if solid else col}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>',
         ".sh{animation:s 5s ease-in-out infinite}@keyframes s{0%,55%{transform:translateX(0)}100%{transform:translateX(520px)}}.ar{animation:a 1.8s ease-in-out infinite}@keyframes a{50%{transform:translateX(6px)}}", label)


def terminal():
    W, H = 660, 480
    rows = [("$", "whoami"), ("", "ravindu · QA engineer, 3 years", QA), ("$", "cat education.txt"),
            ("", "BIT 3rd year · UCSC, University of Colombo", QA), ("$", "ls focus/"),
            ("", "pentesting  web-appsec  blockchain-security", CHAIN), ("$", "./test --scope authorized"),
            ("", "✓ find   ✓ report   ✓ retest the fix", QA)]
    b = [f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="{PANEL}" stroke="{LINE}" stroke-width="2"/><path d="M1 54H{W-1}" stroke="{LINE}" stroke-width="2"/>']
    b += [f'<circle cx="{30+i*26}" cy="28" r="7" fill="{c}"/>' for i, c in enumerate([SEC, CHAIN, QA])]
    b.append(t(W / 2 + 20, 34, "ravindu@lab: ~", 17, MUTED, "m", 'text-anchor="middle"'))
    y, delay = 102, .4
    for r in rows:
        cmd = r[0] == "$"
        if cmd:
            b.append(t(30, y, "$", 20, SEC))
        n = len(r[1])
        b.append(t(56, y, r[1], 20, TEXT if cmd else r[2], "m", 'xml:space="preserve"'))
        d = n * .06 if cmd else .25
        b.append(f'<rect class="cover" x="26" y="{y-24}" width="620" height="34" fill="{PANEL}" style="transform-origin:646px 0;animation:u {d:.2f}s {"steps(%d)" % n if cmd else "ease-out"} {delay:.2f}s both"/>')
        delay += d + (.25 if cmd else .7)
        y += 42
    b.append(t(30, y, "$", 20, SEC) + f'<rect class="cur" x="56" y="{y-18}" width="12" height="23" fill="{QA}"/>')
    save("terminal.svg", W, H, "".join(b), "@keyframes u{from{transform:scaleX(1)}to{transform:scaleX(0)}}.cur{animation:c 1.1s steps(1) infinite}@keyframes c{50%{opacity:0}}",
         "Terminal: QA engineer with 3 years of experience, BIT 3rd year at UCSC, focused on pentesting, web application security and blockchain security")


def radar():
    W, H, cx, cy, R, T = 540, 480, 270, 240, 218, 9
    b = [f'<defs><radialGradient id="r"><stop stop-color="{QA}" stop-opacity=".2"/><stop offset="1" stop-color="{QA}" stop-opacity=".03"/></radialGradient></defs>'
         f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="{PANEL}" stroke="{LINE}" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#r)"/>']
    b += [f'<circle cx="{cx}" cy="{cy}" r="{R*k/3:.0f}" fill="none" stroke="{QA}" stroke-opacity=".28"/>' for k in (1, 2, 3)]
    b.append(f'<path d="M{cx-R} {cy}H{cx+R}M{cx} {cy-R}V{cy+R}" stroke="{QA}" stroke-opacity=".16"/>')
    wedges = ""
    for i in range(24):
        a0, a1 = math.radians(-i * 2.5), math.radians(-(i + 1) * 2.5 - .3)
        wedges += f'<path d="M{cx} {cy}L{cx+R*math.cos(a0):.1f} {cy+R*math.sin(a0):.1f}A{R} {R} 0 0 0 {cx+R*math.cos(a1):.1f} {cy+R*math.sin(a1):.1f}Z" fill="{QA}" opacity="{.3*(1-i/24):.3f}"/>'
    b.append(f'<g class="sw motion">{wedges}<path d="M{cx} {cy}h{R}" stroke="{QA}" stroke-width="2.5"/></g>')
    for s, x, y, col in [("Nmap", 300, 62, SEC), ("Burp Suite", 330, 112, SEC), ("OWASP Top 10", 336, 178, SEC), ("API testing", 352, 262, QA),
                         ("Wireshark", 330, 334, SEC), ("Docker", 296, 402, CHAIN), ("SQL", 190, 418, QA), ("JavaScript", 96, 352, QA),
                         ("Python", 150, 290, QA), ("Linux", 66, 226, CHAIN), ("Wazuh SIEM", 104, 158, SEC), ("Hack The Box", 118, 92, SEC)]:
        ang = math.degrees(math.atan2(y - cy, x - cx)) % 360
        b.append(f'<g class="bl" style="animation-delay:{ang/360*T-T:.2f}s"><circle cx="{x}" cy="{y}" r="6" fill="{col}"/><circle cx="{x}" cy="{y}" r="12" fill="none" stroke="{col}" stroke-opacity=".55"/>' + t(x + 19, y + 6, s, 18) + "</g>")
    b.append(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{QA}"/>')
    save("radar.svg", W, H, "".join(b), f".sw{{transform-origin:{cx}px {cy}px;animation:w {T}s linear infinite}}@keyframes w{{to{{transform:rotate(360deg)}}}}.bl{{animation:l {T}s linear infinite}}@keyframes l{{0%,100%{{opacity:.6}}2%,28%{{opacity:1}}70%{{opacity:.6}}}}",
         "Radar of tools: Nmap, Burp Suite, OWASP Top 10, API testing, Wireshark, Docker, SQL, JavaScript, Python, Linux, Wazuh SIEM, Hack The Box")


def skills():
    W, H = 1200, 136
    rows = [[("Functional testing", QA), ("Regression testing", QA), ("API testing", QA), ("Database testing", QA), ("Test case design", QA), ("Root cause analysis", QA), ("Integration testing", QA)],
            [("Penetration testing", SEC), ("Web app security", SEC), ("Vulnerability assessment", SEC), ("Access control", SEC), ("SSH security", SEC), ("Incident response", SEC), ("Crypto app testing", CHAIN)]]
    b, css = [f'<defs><linearGradient id="f"><stop stop-color="#000"/><stop offset=".07" stop-color="#fff"/><stop offset=".93" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient><mask id="k"><rect width="{W}" height="{H}" fill="url(#f)"/></mask></defs><rect width="{W}" height="{H}" rx="16" fill="{PANEL}"/><g mask="url(#k)">'], ""
    for i, row in enumerate(rows):
        x, items = 0, ""
        for s, col in row:
            w, g = chip(x, 18 + i * 56, s, col, 20, 44)
            items += g
            x += w + 16
        b.append(f'<g class="r{i}">{items}<g transform="translate({x})">{items}</g></g>')
        css += f".r{i}{{animation:q{i} {36+i*6}s linear infinite{' reverse' if i else ''}}}@keyframes q{i}{{to{{transform:translateX(-{x}px)}}}}"
    save("skills.svg", W, H, "".join(b) + "</g>", css, "Skills: " + ", ".join(s for r in rows for s, _ in r))


def workflow():
    W, H = 1200, 230
    steps = [("Test", "Probe features and", "exposed interfaces", QA), ("Investigate", "Trace unauthorized", "access paths", SEC), ("Report", "Assess impact, work", "with the developers", CHAIN), ("Retest", "Confirm the fix", "really holds", QA)]
    b = [f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="{PANEL}" stroke="{LINE}" stroke-width="2"/><path d="M150 66H1050" stroke="{LINE}" stroke-width="4"/><path class="fl" d="M150 66H1050" stroke="{QA}" stroke-width="4" stroke-dasharray="14 22" stroke-opacity=".75"/>']
    for i, (s, l1, l2, col) in enumerate(steps):
        x = 150 + i * 300
        b.append(f'<circle class="pu" style="animation-delay:{i*1.2}s;transform-origin:{x}px 66px" cx="{x}" cy="66" r="26" fill="{col}" fill-opacity=".25"/><circle cx="{x}" cy="66" r="24" fill="{PANEL}" stroke="{col}" stroke-width="3"/>')
        icon = {0: "M-7-9 9 0-7 9Z", 1: "M-9-2a7 7 0 1 0 14 0a7 7 0 1 0-14 0M4 4l7 7", 2: "M-8-10H4l5 5V11H-8ZM-3-1H4M-3 5H4", 3: "M-9 0l6 7L10-7"}[i]
        b.append(f'<path transform="translate({x} 66)" d="{icon}" fill="none" stroke="{col}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
        b.append(t(x, 134, s, 26, TEXT, "s", 'text-anchor="middle" font-weight="700"') + t(x, 168, l1, 20, MUTED, "s", 'text-anchor="middle"') + t(x, 195, l2, 20, MUTED, "s", 'text-anchor="middle"'))
    save("workflow.svg", W, H, "".join(b), ".fl{animation:f 1.6s linear infinite}@keyframes f{to{stroke-dashoffset:-36px}}.pu{animation:p 4.8s ease-out infinite}@keyframes p{0%{transform:scale(1);opacity:1}30%,100%{transform:scale(1.9);opacity:0}}",
         "Test, investigate, report, retest")


def card(name, title, l1, l2, tags, col, art, css):
    W, H = 600, 236
    b = [f'<defs><radialGradient id="g"><stop stop-color="{col}" stop-opacity=".24"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient><clipPath id="c"><rect width="{W}" height="{H}" rx="16"/></clipPath></defs>'
         f'<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{PANEL}"/><circle cx="510" cy="70" r="190" fill="url(#g)"/></g><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="none" stroke="{LINE}" stroke-width="2"/>'
         f'<rect class="tr" x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="none" stroke="{col}" stroke-width="2.5" pathLength="100" stroke-dasharray="16 84"/>',
         t(30, 62, title, 32, TEXT, "s", 'font-weight="700"'), t(30, 104, l1, 20, MUTED, "s"), t(30, 132, l2, 20, MUTED, "s"), f'<g transform="translate(446 36)">{art}</g>']
    x = 30
    for s in tags:
        w, g = chip(x, 174, s, col)
        b.append(g)
        x += w + 10
    save(name, W, H + 12, "".join(b), ".tr{animation:t 8s linear infinite}@keyframes t{to{stroke-dashoffset:-100}}" + css, f"{title}: {l1} {l2}")


def cards():
    bars = "".join(f'<rect class="ba" style="animation-delay:{i*.23:.2f}s;transform-origin:0 92px" x="{i*18}" y="{92-h}" width="11" height="{h}" rx="3" fill="{SEC if i==4 else QA}"/>' for i, h in enumerate([30, 46, 26, 54, 88, 38, 58]))
    card("project-soc-lab.svg", "Wazuh Home SOC Lab", "SIEM lab that watches a Windows 11", "endpoint and maps alerts to ATT&CK.", ["Wazuh", "Ubuntu", "MITRE ATT&CK"], QA, bars, ".ba{animation:b 2.4s ease-in-out infinite}@keyframes b{50%{transform:scaleY(.62)}}")
    lock = f'<path class="sh" d="M32 46V30a24 24 0 0 1 48 0V46" fill="none" stroke="{SEC}" stroke-width="7" stroke-linecap="round"/><rect x="18" y="46" width="76" height="54" rx="10" fill="{SEC}" fill-opacity=".2" stroke="{SEC}" stroke-width="3"/><circle cx="56" cy="69" r="7" fill="{SEC}"/><path d="M56 72V86" stroke="{SEC}" stroke-width="5" stroke-linecap="round"/>'
    card("project-red-hunter.svg", "Red Hunter", "Command-line dictionary tool for", "auditing MD5 and SHA password hashes.", ["Python", "CLI", "Hashing"], SEC, lock, ".sh{animation:u 4s ease-in-out infinite}@keyframes u{0%,45%,100%{transform:none}60%,85%{transform:translateY(-11px)}}")
    moon = f'<rect x="0" y="22" width="122" height="60" rx="30" fill="{CHAIN}" fill-opacity=".14" stroke="{CHAIN}" stroke-width="3"/><g class="mo"><circle cx="30" cy="52" r="21" fill="{CHAIN}"/><circle class="bi" cx="39" cy="45" r="17" fill="#2c2722"/></g>'
    card("project-duskify.svg", "Duskify", "Chrome extension that gives light", "websites a dark theme, with no flash.", ["JavaScript", "Manifest V3"], CHAIN, moon, ".mo{transform:translateX(62px);animation:m 6s ease-in-out infinite}@keyframes m{0%,40%{transform:translateX(62px)}55%,85%{transform:none}100%{transform:translateX(62px)}}.bi{animation:i 6s ease-in-out infinite}@keyframes i{0%,40%,100%{opacity:1}55%,85%{opacity:0}}")
    checks = "".join(f'<g class="ck" style="animation-delay:{i*.6}s"><rect y="{i*34}" width="26" height="26" rx="7" fill="{QA}" fill-opacity=".18" stroke="{QA}" stroke-width="2.5"/><path d="M7 {13+i*34}l5 6 8-11" fill="none" stroke="{QA}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g><rect x="38" y="{9+i*34}" width="{[80,58,70][i]}" height="8" rx="4" fill="{QA}" fill-opacity=".35"/>' for i in range(3))
    card("project-qa-cicd.svg", "QA CI/CD Ecommerce", "Early-stage Spring Boot shop, my", "base for practising test automation.", ["Java 17", "Spring Boot", "PostgreSQL"], QA, checks, ".ck{animation:c 4s ease-in-out infinite}@keyframes c{0%,100%{opacity:.35}25%,75%{opacity:1}}")


def divider():
    pulse = "M0 24H470l16-14 18 30 20-38 18 34 12-12H1200"
    save("divider.svg", 1200, 46, f'<defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="0" x2="1200" y1="0" y2="0"><stop stop-color="{QA}"/><stop offset=".5" stop-color="{SEC}"/><stop offset="1" stop-color="{CHAIN}"/></linearGradient></defs><path d="{pulse}" fill="none" stroke="url(#g)" stroke-opacity=".35" stroke-width="2"/><path class="p motion" d="{pulse}" fill="none" stroke="url(#g)" stroke-width="3.5" stroke-linecap="round" pathLength="100" stroke-dasharray="12 100"/>',
         ".p{animation:p 5s linear infinite}@keyframes p{from{stroke-dashoffset:12px}to{stroke-dashoffset:-100px}}", "")


def footer():
    W, H = 1200, 190
    rnd = random.Random(7)
    b = [f'<defs><clipPath id="c"><rect width="{W}" height="{H}" rx="18"/></clipPath><radialGradient id="g" cx=".5" cy=".5" r=".5"><stop offset=".45" stop-color="{BG}"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></radialGradient></defs><g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{BG}"/>']
    for i in range(40):
        col = rnd.choice([QA, QA, SEC, CHAIN])
        g = "".join(t(12 + i * 30, 20 + k * 24, rnd.choice("0123456789abcdef"), 18, col, "m", f'opacity="{.15+.09*k:.2f}"') for k in range(8))
        b.append(f'<g class="f" style="animation-duration:{rnd.uniform(5,11):.1f}s;animation-delay:-{rnd.uniform(0,11):.1f}s">{g}</g>')
    b.append(f'<ellipse cx="600" cy="95" rx="480" ry="150" fill="url(#g)"/>' + t(600, 98, "Breaking. Building. Securing.", 44, TEXT, "s", 'text-anchor="middle" font-weight="800"') + t(600, 136, "Always learning. Always improving.", 21, MUTED, "s", 'text-anchor="middle"') + "</g>")
    save("footer.svg", W, H, "".join(b), ".f{animation:f linear infinite}@keyframes f{from{transform:translateY(-200px)}to{transform:translateY(200px)}}", "Breaking. Building. Securing.")


if __name__ == "__main__":
    header(); terminal(); radar(); skills(); workflow(); cards(); divider(); footer()
    button("button-soc.svg", "Open my SOC lab", QA, True)
    button("button-hunter.svg", "See Red Hunter", SEC)
    button("button-repos.svg", "Browse all repos", CHAIN)
    print("built", len(list(OUT.glob("*.svg"))), "files")
