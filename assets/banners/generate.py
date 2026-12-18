import os, random, sys
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
W, H = 1200, 300
MONO = "'JetBrains Mono','Fira Code',Consolas,'DejaVu Sans Mono',monospace"
SANS = "'Segoe UI','Inter','Helvetica Neue',Arial,sans-serif"
NAME = "Saksham Paliwal"
ROLES = "DevOps · DevSecOps · MLOps · Cloud Security"
G = "#00FF9C"
def svg(body, defs="", style=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{NAME} — {ROLES}">
<title>{NAME} — {ROLES}</title>
<defs>{defs}</defs>
<style>{style}</style>
{body}
</svg>'''

# 1. Terminal
def terminal():
    st = f"""
.t{{font-family:{MONO};font-size:20px;fill:#8b949e}} .p{{fill:{G}}}
.n{{font-family:{SANS};font-weight:800;font-size:54px;fill:#f0f6fc}}
.r{{font-family:{MONO};font-size:21px;fill:{G}}}
.ok{{font-family:{MONO};font-size:19px;fill:#3fb950}}
.l{{opacity:0;animation:in .4s ease forwards}}
.l1{{animation-delay:.3s}}.l2{{animation-delay:1.1s}}.l3{{animation-delay:1.9s}}.l4{{animation-delay:2.6s}}.l5{{animation-delay:3.4s}}.l6{{animation-delay:4.3s}}
@keyframes in{{to{{opacity:1}}}}
.cur{{animation:blink 1s steps(1) infinite}} @keyframes blink{{50%{{opacity:0}}}}
"""
    b = f'''<rect width="{W}" height="{H}" rx="14" fill="#0d1117"/>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="none" stroke="#30363d"/>
<rect width="{W}" height="40" rx="14" fill="#161b22"/><rect y="26" width="{W}" height="14" fill="#161b22"/>
<circle cx="28" cy="20" r="7" fill="#ff5f57"/><circle cx="52" cy="20" r="7" fill="#febc2e"/><circle cx="76" cy="20" r="7" fill="#28c840"/>
<text x="600" y="26" text-anchor="middle" class="t" style="font-size:15px">saksham@secops: ~</text>
<text x="40" y="82" class="t l l1"><tspan class="p">➜</tspan>  ~ whoami</text>
<text x="40" y="142" class="n l l2">{NAME}</text>
<text x="40" y="184" class="t l l3"><tspan class="p">➜</tspan>  ~ cat roles.txt</text>
<text x="40" y="214" class="r l l4">{ROLES}</text>
<text x="40" y="256" class="t l l5"><tspan class="p">➜</tspan>  ~ trivy image --severity CRITICAL saksham/platform</text>
<text x="40" y="284" class="ok l l6">✔ 0 critical vulnerabilities · policies enforced <tspan class="cur" fill="{G}">█</tspan></text>'''
    return svg(b, style=st)

# 2. Matrix + shield
def matrix():
    random.seed(7)
    cols = []
    for i in range(48):
        x = 12 + i*25
        chars = "".join(random.choice("01") for _ in range(24))
        dur = random.uniform(6, 14); delay = -random.uniform(0, 14)
        op = random.uniform(.12, .35)
        tsp = "".join(f'<tspan x="{x}" dy="22">{c}</tspan>' for c in chars)
        cols.append(f'<text class="m" opacity="{op:.2f}" style="animation-duration:{dur:.1f}s;animation-delay:{delay:.1f}s"><tspan x="{x}" y="-540"></tspan>{tsp}</text>')
    st = f"""
.m{{font-family:{MONO};font-size:18px;fill:{G};animation:fall linear infinite}}
@keyframes fall{{from{{transform:translateY(0)}}to{{transform:translateY(840px)}}}}
.n{{font-family:{SANS};font-weight:800;font-size:60px;fill:#f0f6fc}}
.r{{font-family:{MONO};font-size:21px;fill:{G}}}
.s{{font-family:{MONO};font-size:14px;fill:#8b949e;letter-spacing:4px}}
.glow{{animation:pulse 2.4s ease-in-out infinite}} @keyframes pulse{{50%{{opacity:.55}}}}
"""
    d = f'''<radialGradient id="v" cx="50%" cy="50%" r="65%"><stop offset="35%" stop-color="#0d1117" stop-opacity=".92"/><stop offset="100%" stop-color="#0d1117" stop-opacity=".2"/></radialGradient>
<linearGradient id="sh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{G}"/><stop offset="1" stop-color="#00b36b"/></linearGradient>
<clipPath id="c"><rect width="{W}" height="{H}" rx="14"/></clipPath>'''
    b = f'''<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="#05080d"/>{"".join(cols)}<rect width="{W}" height="{H}" fill="url(#v)"/></g>
<g transform="translate(250,150)">
 <path class="glow" d="M0,-92 L74,-62 V8 C74,56 40,84 0,100 C-40,84 -74,56 -74,8 V-62 Z" fill="none" stroke="{G}" stroke-width="3" opacity=".35" transform="scale(1.12)"/>
 <path d="M0,-92 L74,-62 V8 C74,56 40,84 0,100 C-40,84 -74,56 -74,8 V-62 Z" fill="#0d1117" stroke="url(#sh)" stroke-width="5"/>
 <rect x="-26" y="-6" width="52" height="42" rx="7" fill="url(#sh)"/>
 <path d="M-16,-6 V-24 A16,16 0 0 1 16,-24 V-6" fill="none" stroke="url(#sh)" stroke-width="7"/>
 <circle cy="12" r="6" fill="#0d1117"/><rect x="-2.5" y="12" width="5" height="13" fill="#0d1117"/>
</g>
<text x="380" y="122" class="s">SECURE · BY · DEFAULT</text>
<text x="378" y="186" class="n">{NAME}</text>
<text x="380" y="226" class="r">{ROLES}</text>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="none" stroke="#1f6f4a"/>'''
    return svg(b, d, st)

# 3. Radar scan
def radar():
    st = f"""
.n{{font-family:{SANS};font-weight:800;font-size:58px;fill:#f0f6fc}}
.r{{font-family:{MONO};font-size:20px;fill:{G}}}
.s{{font-family:{MONO};font-size:14px;fill:#8b949e;letter-spacing:3px}}
.st{{font-family:{MONO};font-size:15px;fill:#c9d1d9}}
.k{{fill:{G}}}
.sweep{{transform-origin:200px 150px;animation:spin 4s linear infinite}} @keyframes spin{{to{{transform:rotate(360deg)}}}}
.b{{animation:blip 4s ease-out infinite;opacity:0}} @keyframes blip{{0%{{opacity:1}}60%{{opacity:0}}100%{{opacity:0}}}}
.live{{animation:bl 1.2s steps(1) infinite}} @keyframes bl{{50%{{opacity:.2}}}}
"""
    d = f'''<radialGradient id="sw" cx="0" cy="1" r="1"><stop offset="0" stop-color="{G}" stop-opacity=".55"/><stop offset="1" stop-color="{G}" stop-opacity="0"/></radialGradient>
<linearGradient id="bg" x1="0" x2="1"><stop offset="0" stop-color="#03140d"/><stop offset=".45" stop-color="#0d1117"/></linearGradient>
<pattern id="grid" width="30" height="30" patternUnits="userSpaceOnUse"><path d="M30 0H0V30" fill="none" stroke="#14301f" stroke-width="1"/></pattern>'''
    rings = "".join(f'<circle cx="200" cy="150" r="{r}" fill="none" stroke="{G}" stroke-opacity=".28"/>' for r in (40, 80, 120))
    b = f'''<rect width="{W}" height="{H}" rx="14" fill="url(#bg)"/><rect width="{W}" height="{H}" rx="14" fill="url(#grid)" opacity=".6"/>
{rings}<line x1="80" y1="150" x2="320" y2="150" stroke="{G}" stroke-opacity=".2"/><line x1="200" y1="30" x2="200" y2="270" stroke="{G}" stroke-opacity=".2"/>
<g class="sweep"><path d="M200,150 L200,30 A120,120 0 0 1 304,90 Z" fill="url(#sw)"/><line x1="200" y1="150" x2="200" y2="30" stroke="{G}" stroke-width="2"/></g>
<circle class="b" cx="262" cy="104" r="5" fill="#ff5f57" style="animation-delay:.45s"/>
<circle class="b" cx="150" cy="200" r="5" fill="{G}" style="animation-delay:2.4s"/>
<circle class="b" cx="236" cy="222" r="4" fill="{G}" style="animation-delay:1.6s"/>
<circle cx="200" cy="150" r="4" fill="{G}"/>
<text x="390" y="92" class="s"><tspan class="live" fill="#ff5f57">●</tspan> SECURITY SCAN // ACTIVE</text>
<text x="388" y="158" class="n">{NAME}</text>
<text x="390" y="196" class="r">{ROLES}</text>
<text x="390" y="246" class="st">THREATS <tspan class="k">0</tspan>   ·   POLICIES <tspan class="k">ENFORCED</tspan>   ·   PIPELINE <tspan class="k">SECURE</tspan></text>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="none" stroke="#1f6f4a"/>'''
    return svg(b, d, st)

# 4. Circuit lock
def circuit():
    st = f"""
.n{{font-family:{SANS};font-weight:800;font-size:56px;fill:#f0f6fc}}
.r{{font-family:{MONO};font-size:20px;fill:{G}}}
.s{{font-family:{MONO};font-size:13px;fill:#7d8590;letter-spacing:5px}}
.tr{{fill:none;stroke:#1d3b2c;stroke-width:2}}
.fl{{fill:none;stroke:{G};stroke-width:2.5;stroke-dasharray:24 400;animation:flow 3.2s linear infinite}}
@keyframes flow{{from{{stroke-dashoffset:424}}to{{stroke-dashoffset:0}}}}
.pad{{fill:#0d1117;stroke:{G};stroke-width:2}}
.lk{{animation:glow 2.4s ease-in-out infinite}} @keyframes glow{{50%{{opacity:.6}}}}
"""
    L = ["M0,60 H110 L140,90 H230 L260,110 H300", "M0,150 H210 L240,140 H300", "M0,240 H100 L130,210 H220 L250,190 H300",
         "M1200,60 H1090 L1060,90 H970 L940,110 H900", "M1200,150 H990 L960,140 H900", "M1200,240 H1100 L1070,210 H980 L950,190 H900"]
    traces = "".join(f'<path class="tr" d="{p}"/><path class="fl" d="{p}" style="animation-delay:-{i*0.55:.2f}s"/>' for i, p in enumerate(L))
    pads = "".join(f'<circle class="pad" cx="{x}" cy="{y}" r="5"/>' for x, y in [(300,110),(300,140),(300,190),(900,110),(900,140),(900,190)])
    d = f'''<radialGradient id="bg" cx="50%" cy="45%" r="70%"><stop offset="0" stop-color="#0f2a1e"/><stop offset=".6" stop-color="#0b1015"/><stop offset="1" stop-color="#06090d"/></radialGradient>'''
    b = f'''<rect width="{W}" height="{H}" rx="14" fill="url(#bg)"/>{traces}{pads}
<g class="lk" transform="translate(600,70)"><rect x="-17" y="-4" width="34" height="28" rx="5" fill="{G}"/><path d="M-10,-4 V-14 A10,10 0 0 1 10,-14 V-4" fill="none" stroke="{G}" stroke-width="5"/><circle cy="8" r="4" fill="#0d1117"/></g>
<text x="600" y="160" text-anchor="middle" class="n">{NAME}</text>
<text x="600" y="198" text-anchor="middle" class="r">{ROLES}</text>
<text x="600" y="246" text-anchor="middle" class="s">SHIFT LEFT · ZERO TRUST · SECURE BY DEFAULT</text>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="none" stroke="#1f6f4a"/>'''
    return svg(b, d, st)

# 5. Zero-trust mesh
def mesh():
    nodes = [(700,70),(820,40),(940,95),(1060,55),(1140,140),(760,170),(880,190),(1010,170),(1110,240),(720,260),(850,265),(980,250)]
    edges = [(0,1),(1,2),(2,3),(3,4),(0,5),(5,6),(6,2),(6,7),(7,3),(7,4),(7,8),(5,9),(9,10),(10,6),(10,11),(11,7),(11,8),(1,6),(2,7)]
    st = f"""
.n{{font-family:{SANS};font-weight:800;font-size:56px;fill:#f0f6fc}}
.r{{font-family:{MONO};font-size:19px;fill:{G}}}
.s{{font-family:{MONO};font-size:13px;fill:#7d8590;letter-spacing:4px}}
.e{{stroke:#2a4a3a;stroke-width:1.5}}
.nd{{fill:#0d1117;stroke:{G};stroke-width:2}}
.pk{{fill:{G}}}
.pu{{animation:pu 3s ease-in-out infinite;transform-box:fill-box;transform-origin:center}} @keyframes pu{{50%{{transform:scale(1.35);opacity:.5}}}}
"""
    def hexp(x, y, r=13):
        import math
        return " ".join(f"{x+r*math.cos(math.radians(60*k-30)):.1f},{y+r*math.sin(math.radians(60*k-30)):.1f}" for k in range(6))
    es = "".join(f'<line class="e" x1="{nodes[a][0]}" y1="{nodes[a][1]}" x2="{nodes[b][0]}" y2="{nodes[b][1]}"/>' for a, b in edges)
    pk = ""
    for i, (a, b) in enumerate(edges[::2]):
        (x1, y1), (x2, y2) = nodes[a], nodes[b]
        pk += f'<circle class="pk" r="3.5"><animateMotion dur="{2.2+i*0.3:.1f}s" repeatCount="indefinite" begin="-{i*0.4:.1f}s" path="M{x1},{y1} L{x2},{y2}"/></circle>'
    ns = "".join(f'<polygon class="nd{" pu" if i%4==0 else ""}" points="{hexp(x,y)}" style="animation-delay:-{i*0.5:.1f}s"/>' for i, (x, y) in enumerate(nodes))
    d = f'''<linearGradient id="bg" x1="0" x2="1"><stop offset="0" stop-color="#0d1117"/><stop offset=".55" stop-color="#0d1117"/><stop offset="1" stop-color="#062a1a"/></linearGradient>
<linearGradient id="fade" x1="0" x2="1"><stop offset=".5" stop-color="#0d1117" stop-opacity="1"/><stop offset=".62" stop-color="#0d1117" stop-opacity="0"/></linearGradient>'''
    b = f'''<rect width="{W}" height="{H}" rx="14" fill="url(#bg)"/>{es}{pk}{ns}
<text x="60" y="98" class="s">ZERO TRUST // VERIFIED</text>
<text x="58" y="164" class="n">{NAME}</text>
<text x="60" y="204" class="r">{ROLES}</text>
<rect x="60" y="232" width="120" height="3" rx="1.5" fill="{G}"/>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="none" stroke="#1f6f4a"/>'''
    return svg(b, d, st)

for n, f in [("1-terminal", terminal), ("2-matrix-shield", matrix), ("3-radar-scan", radar), ("4-circuit-lock", circuit), ("5-zero-trust-mesh", mesh)]:
    open(os.path.join(out, n + ".svg"), "w").write(f())
print("ok")

# Footer matching design 5
def mesh_footer():
    import math
    FW, FH = 1200, 90
    xs = list(range(60, 1200, 90))
    ys = [45 + (18 if i % 2 else -18) for i in range(len(xs))]
    nodes = list(zip(xs, ys))
    def hexp(x, y, r=7):
        return " ".join(f"{x+r*math.cos(math.radians(60*k-30)):.1f},{y+r*math.sin(math.radians(60*k-30)):.1f}" for k in range(6))
    es = "".join(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="#2a4a3a" stroke-width="1.5"/>' for a, b in zip(nodes, nodes[1:]))
    path = "M" + " L".join(f"{x},{y}" for x, y in nodes)
    pk = "".join(f'<circle r="3" fill="{G}"><animateMotion dur="9s" begin="-{i*2.25}s" repeatCount="indefinite" path="{path}"/></circle>' for i in range(4))
    ns = "".join(f'<polygon points="{hexp(x,y)}" fill="#0d1117" stroke="{G}" stroke-width="1.6" opacity="{1 if i%3==0 else .55}"/>' for i, (x, y) in enumerate(nodes) if not 330 < x < 870)
    mask = f'<rect x="330" y="0" width="540" height="{FH}" fill="#0d1117"/>'
    txt = f'<text x="600" y="51" text-anchor="middle" style="font-family:{MONO};font-size:15px;fill:#7d8590;letter-spacing:3px">SECURE BY DEFAULT · AUTOMATED BY DESIGN</text>'
    d = f'<linearGradient id="fbg" x1="0" x2="1"><stop offset="0" stop-color="#062a1a"/><stop offset=".27" stop-color="#0d1117"/><stop offset=".73" stop-color="#0d1117"/><stop offset="1" stop-color="#062a1a"/></linearGradient>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{FW}" height="{FH}" viewBox="0 0 {FW} {FH}" role="img" aria-label="Secure by default, automated by design">
<defs>{d}</defs><rect width="{FW}" height="{FH}" rx="14" fill="url(#fbg)"/>{es}{pk}{mask}{ns}{txt}
<rect x="0.5" y="0.5" width="{FW-1}" height="{FH-1}" rx="14" fill="none" stroke="#1f6f4a"/></svg>'''
open(os.path.join(out, "5-zero-trust-mesh-footer.svg"), "w").write(mesh_footer())
