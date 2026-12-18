import os, sys, math, random
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
W, H = 560, 400
G="#00FF9C"; DIM="#2a4a3a"; BG="#0d1117"; RED="#ff5f57"; TXT="#7d8590"; WHITE="#e6edf3"
MONO="'JetBrains Mono','Fira Code',Consolas,'DejaVu Sans Mono',monospace"
BASE=f".m{{font-family:{MONO}}} .lbl{{font-family:{MONO};font-size:13px;fill:{TXT};letter-spacing:3px}} .g{{fill:{G}}}"
def frame(body, label, defs="", style=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{label}">
<title>{label}</title>
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BG}"/><stop offset=".6" stop-color="{BG}"/><stop offset="1" stop-color="#062a1a"/></linearGradient>
<clipPath id="cl"><rect width="{W}" height="{H}" rx="14"/></clipPath>{defs}</defs>
<style>{BASE}{style}</style>
<rect width="{W}" height="{H}" rx="14" fill="url(#bg)"/>
<g clip-path="url(#cl)">{body}</g>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="14" fill="none" stroke="#1f6f4a"/>
</svg>'''
def hexp(x,y,r):
    return " ".join(f"{x+r*math.cos(math.radians(60*k-30)):.1f},{y+r*math.sin(math.radians(60*k-30)):.1f}" for k in range(6))
def lock(x,y,s=1,fill=G,hole=BG):
    return f'''<g transform="translate({x},{y}) scale({s})"><rect x="-22" y="-4" width="44" height="36" rx="7" fill="{fill}"/><path d="M-13,-4 V-17 A13,13 0 0 1 13,-17 V-4" fill="none" stroke="{fill}" stroke-width="7"/><circle cy="11" r="5" fill="{hole}"/><rect x="-2.5" y="11" width="5" height="11" fill="{hole}"/></g>'''
def shield(x,y,s=1,stroke=G,fill=BG,w=4):
    return f'<path transform="translate({x},{y}) scale({s})" d="M0,-92 L74,-62 V8 C74,56 40,84 0,100 C-40,84 -74,56 -74,8 V-62 Z" fill="{fill}" stroke="{stroke}" stroke-width="{w}"/>'
def grid():
    return f'<defs><pattern id="gr" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0V28" fill="none" stroke="#14301f"/></pattern></defs><rect width="{W}" height="{H}" fill="url(#gr)" opacity=".55"/>'
D = {}

# 1 Shield pulse
D["01-shield-pulse"] = frame(grid() + "".join(
    f'<g transform="translate(280,190)"><path class="ring" style="animation-delay:{i*1}s" d="M0,-92 L74,-62 V8 C74,56 40,84 0,100 C-40,84 -74,56 -74,8 V-62 Z" fill="none" stroke="{G}" stroke-width="2"/></g>' for i in range(3))
    + shield(280,190,1.05) + lock(280,182,1.3)
    + f'<text x="280" y="370" text-anchor="middle" class="lbl">PROTECTED</text>',
    "Shield with padlock and pulse rings",
    style=f".ring{{transform-box:fill-box;transform-origin:center;animation:ring 3s ease-out infinite;opacity:0}} @keyframes ring{{0%{{transform:scale(1);opacity:.7}}100%{{transform:scale(1.9);opacity:0}}}}")

# 2 Radar
rings = "".join(f'<circle cx="280" cy="190" r="{r}" fill="none" stroke="{G}" stroke-opacity=".28"/>' for r in (50,100,150))
D["02-radar"] = frame(grid() + rings +
    f'''<line x1="130" y1="190" x2="430" y2="190" stroke="{G}" stroke-opacity=".2"/><line x1="280" y1="40" x2="280" y2="340" stroke="{G}" stroke-opacity=".2"/>
<g class="sw"><path d="M280,190 L280,40 A150,150 0 0 1 410,115 Z" fill="url(#swg)"/><line x1="280" y1="190" x2="280" y2="40" stroke="{G}" stroke-width="2"/></g>
<circle class="b" cx="356" cy="132" r="6" fill="{RED}" style="animation-delay:.5s"/><circle class="b" cx="210" cy="250" r="5" fill="{G}" style="animation-delay:2.5s"/><circle class="b" cx="330" cy="280" r="5" fill="{G}" style="animation-delay:1.7s"/>
<circle cx="280" cy="190" r="5" fill="{G}"/><text x="280" y="375" text-anchor="middle" class="lbl">THREATS · 0</text>''',
    "Radar scanning for threats",
    defs=f'<radialGradient id="swg" cx="0" cy="1" r="1"><stop offset="0" stop-color="{G}" stop-opacity=".55"/><stop offset="1" stop-color="{G}" stop-opacity="0"/></radialGradient>',
    style=f".sw{{transform-origin:280px 190px;animation:spin 4s linear infinite}}@keyframes spin{{to{{transform:rotate(360deg)}}}} .b{{opacity:0;animation:bl 4s ease-out infinite}}@keyframes bl{{0%{{opacity:1}}60%,100%{{opacity:0}}}}")

# 3 Kubernetes wheel in hexagon with orbiting packets
spokes = "".join(f'<line x1="0" y1="0" x2="{52*math.cos(math.radians(a)):.1f}" y2="{52*math.sin(math.radians(a)):.1f}" stroke="{G}" stroke-width="7" stroke-linecap="round"/>' for a in range(-90,270,360//7))
orb = "".join(f'<circle r="5" fill="{G}"><animateMotion dur="6s" begin="-{i*1.5}s" repeatCount="indefinite" path="M280,40 A150,150 0 1 1 279.9,40"/></circle>' for i in range(4))
D["03-k8s-policy"] = frame(grid() +
    f'''<circle cx="280" cy="190" r="150" fill="none" stroke="{DIM}" stroke-dasharray="4 8"/>{orb}
<polygon points="{hexp(280,190,105)}" fill="{BG}" stroke="{G}" stroke-width="3"/>
<g transform="translate(280,190)" class="wh"><circle r="62" fill="none" stroke="{G}" stroke-width="7"/>{spokes}<circle r="16" fill="{BG}" stroke="{G}" stroke-width="7"/></g>
<text x="280" y="375" text-anchor="middle" class="lbl">POLICY · ENFORCED</text>''',
    "Kubernetes cluster with enforced policies",
    style=".wh{animation:spin 18s linear infinite} @keyframes spin{to{transform:translate(280px,190px) rotate(360deg)}}")

# 4 Secure pipeline
stages = ["COMMIT","SAST","SECRETS","IMAGE","DEPLOY"]
xs = [70,175,280,385,490]
st = ""
for i,(x,n) in enumerate(zip(xs,stages)):
    st += f'<polygon points="{hexp(x,190,32)}" fill="{BG}" stroke="{DIM}" stroke-width="2.5"/><polygon class="on" style="animation-delay:{i*0.8}s" points="{hexp(x,190,32)}" fill="none" stroke="{G}" stroke-width="3"/>'
    st += f'<path class="ck" style="animation-delay:{i*0.8}s" d="M{x-11},190 l8,8 l15,-17" fill="none" stroke="{G}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    st += f'<text x="{x}" y="248" text-anchor="middle" class="m" style="font-size:12px;fill:{TXT};letter-spacing:1px">{n}</text>'
D["04-secure-pipeline"] = frame(grid() +
    f'''<line x1="70" y1="190" x2="490" y2="190" stroke="{DIM}" stroke-width="3"/>
<line x1="70" y1="190" x2="490" y2="190" stroke="{G}" stroke-width="3" class="prog"/>{st}
<circle r="6" fill="{G}"><animateMotion dur="4s" repeatCount="indefinite" path="M70,190 H490"/></circle>
<text x="280" y="110" text-anchor="middle" class="m" style="font-size:16px;fill:{WHITE}">git push → production</text>
<text x="280" y="320" text-anchor="middle" class="lbl">EVERY COMMIT · SCANNED</text>''',
    "Secure CI/CD pipeline with security gates",
    style=f".on,.ck{{opacity:0;animation:on 4s linear infinite}} @keyframes on{{0%{{opacity:0}}5%,85%{{opacity:1}}100%{{opacity:0}}}} .prog{{stroke-dasharray:420;animation:pr 4s linear infinite}} @keyframes pr{{from{{stroke-dashoffset:420}}to{{stroke-dashoffset:0}}}}")

# 5 Trivy terminal
lines = [("$ trivy image saksham/platform:latest", WHITE),("Scanning layers ........ done", TXT),("", TXT),
         ("SEVERITY    COUNT", TXT),("CRITICAL    0", G),("HIGH        0", G),("MEDIUM      0", G),("", TXT),("✔ image clean · pushed to registry", G)]
tl = "".join(f'<text x="34" y="{92+i*28}" class="m tl" xml:space="preserve" style="white-space:pre;font-size:16px;fill:{c};animation-delay:{0.3+i*0.45:.2f}s">{t}</text>' for i,(t,c) in enumerate(lines) if t)
D["05-scan-terminal"] = frame(
    f'''<rect width="{W}" height="42" fill="#161b22"/><circle cx="26" cy="21" r="6.5" fill="#ff5f57"/><circle cx="48" cy="21" r="6.5" fill="#febc2e"/><circle cx="70" cy="21" r="6.5" fill="#28c840"/>
<text x="280" y="26" text-anchor="middle" class="m" style="font-size:13px;fill:{TXT}">image-scan</text>{tl}
<rect x="34" y="{92+9*28-16}" width="10" height="18" fill="{G}" class="cur"/>''',
    "Container image scan with zero vulnerabilities",
    style=".tl{opacity:0;animation:in .3s forwards} @keyframes in{to{opacity:1}} .cur{animation:bk 1s steps(1) infinite} @keyframes bk{50%{opacity:0}}")

# 6 Fingerprint scan
fp = ""
for i,r in enumerate(range(14,112,13)):
    c = 2*math.pi*r*1.12
    gap = 18 + (i*23)%40
    fp += f'<ellipse cx="280" cy="195" rx="{r*0.82:.1f}" ry="{r:.1f}" fill="none" stroke="{G}" stroke-width="4" stroke-linecap="round" stroke-dasharray="{c*0.62:.0f} {gap} {c*0.2:.0f} {gap}" stroke-dashoffset="{i*37}" opacity=".85"/>'
D["06-identity-scan"] = frame(grid() +
    f'''<rect x="150" y="60" width="260" height="260" rx="20" fill="none" stroke="{DIM}" stroke-width="2"/>
<path d="M150,95 V60 H185 M375,60 H410 V95 M410,285 V320 H375 M185,320 H150 V285" fill="none" stroke="{G}" stroke-width="4"/>
<g clip-path="url(#fpc)">{fp}</g>
<g clip-path="url(#fpc)"><g class="scan"><rect x="150" y="60" width="260" height="3" fill="{G}"/><rect x="150" y="22" width="260" height="40" fill="url(#sg)"/></g></g>
<text x="280" y="365" text-anchor="middle" class="lbl">IDENTITY · VERIFIED</text>''',
    "Fingerprint identity verification scan",
    defs=f'<clipPath id="fpc"><rect x="160" y="70" width="240" height="240"/></clipPath><linearGradient id="sg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{G}" stop-opacity="0"/><stop offset="1" stop-color="{G}" stop-opacity=".35"/></linearGradient>',
    style=".scan{animation:sc 2.8s ease-in-out infinite alternate} @keyframes sc{from{transform:translateY(0)}to{transform:translateY(257px)}}")

# 7 Circuit lock
L = ["M0,80 H90 L120,110 H200 L230,150 H250","M0,190 H250","M0,300 H90 L120,270 H200 L230,230 H250",
     "M560,80 H470 L440,110 H360 L330,150 H310","M560,190 H310","M560,300 H470 L440,270 H360 L330,230 H310"]
tr = "".join(f'<path d="{p}" fill="none" stroke="#1d3b2c" stroke-width="2"/><path class="fl" style="animation-delay:-{i*0.5}s" d="{p}" fill="none" stroke="{G}" stroke-width="2.5"/>' for i,p in enumerate(L))
D["07-circuit-lock"] = frame(
    f'''<rect width="{W}" height="{H}" fill="url(#rg)"/>{tr}
<rect x="230" y="120" width="100" height="140" rx="16" fill="{BG}" stroke="{G}" stroke-width="2.5"/>
<g class="gl">{lock(280,190,1.4)}</g>
<text x="280" y="365" text-anchor="middle" class="lbl">ENCRYPTED · AT · REST</text>''',
    "Padlock with circuit traces",
    defs=f'<radialGradient id="rg" cx="50%" cy="48%" r="60%"><stop offset="0" stop-color="#0f2a1e"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></radialGradient>',
    style=".fl{stroke-dasharray:22 380;animation:fl 3s linear infinite} @keyframes fl{from{stroke-dashoffset:402}to{stroke-dashoffset:0}} .gl{animation:gl 2.4s ease-in-out infinite} @keyframes gl{50%{opacity:.6}}")

# 8 Container scan
cube = f'''<g transform="translate(280,195)">
<path d="M0,-95 L100,-45 V65 L0,115 L-100,65 V-45 Z" fill="{BG}" stroke="{G}" stroke-width="3"/>
<path d="M-100,-45 L0,5 L100,-45 M0,5 V115" fill="none" stroke="{G}" stroke-width="3"/>
<path d="M-70,-10 V80 M-40,5 V95 M70,-10 V80 M40,5 V95" stroke="{DIM}" stroke-width="3"/></g>'''
D["08-container-scan"] = frame(grid() + cube +
    f'''<g class="laser"><rect x="140" y="95" width="280" height="2.5" fill="{G}"/><rect x="140" y="97" width="280" height="30" fill="url(#lg)"/></g>
<g class="ok"><rect x="350" y="70" width="120" height="34" rx="17" fill="{BG}" stroke="{G}" stroke-width="2"/><text x="410" y="92" text-anchor="middle" class="m" style="font-size:14px;fill:{G};letter-spacing:2px">✔ CLEAN</text></g>
<text x="280" y="370" text-anchor="middle" class="lbl">CONTAINER · SCANNED</text>''',
    "Container image being scanned",
    defs=f'<linearGradient id="lg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{G}" stop-opacity=".35"/><stop offset="1" stop-color="{G}" stop-opacity="0"/></linearGradient>',
    style=".laser{animation:lz 3s ease-in-out infinite alternate} @keyframes lz{from{transform:translateY(0)}to{transform:translateY(210px)}} .ok{animation:ok 3s ease-in-out infinite alternate} @keyframes ok{0%,70%{opacity:0}100%{opacity:1}}")

# 9 Firewall: packets approach core, red blocked
paths = [("M20,60 L230,165",G,0),("M540,70 L330,165",RED,1),("M30,330 L230,215",G,2),("M540,320 L330,215",G,3),("M280,10 L280,120",RED,4),("M280,390 L280,260",G,5)]
pk=""
for i,(p,c,k) in enumerate(paths):
    pk += f'<path d="{p}" stroke="{DIM}" stroke-width="2" stroke-dasharray="5 7"/>'
    if c==RED:
        pk += f'<circle r="6" fill="{RED}"><animateMotion dur="3s" begin="-{k*0.5}s" repeatCount="indefinite" path="{p}" keyPoints="0;0.78;0.78" keyTimes="0;0.7;1" calcMode="linear"/><animate attributeName="opacity" values="1;1;0" keyTimes="0;0.7;1" dur="3s" begin="-{k*0.5}s" repeatCount="indefinite"/></circle>'
    else:
        pk += f'<circle r="5" fill="{G}"><animateMotion dur="3s" begin="-{k*0.5}s" repeatCount="indefinite" path="{p}"/></circle>'
D["09-zero-trust-firewall"] = frame(grid() + pk +
    f'''<circle cx="280" cy="190" r="92" fill="none" stroke="{G}" stroke-width="2" stroke-dasharray="8 6" class="rot"/>
<polygon points="{hexp(280,190,62)}" fill="{BG}" stroke="{G}" stroke-width="3"/>{lock(280,184,1.0)}
<text x="280" y="375" text-anchor="middle" class="lbl">VERIFY · EVERY · REQUEST</text>''',
    "Zero-trust boundary allowing verified traffic and blocking threats",
    style=".rot{transform-origin:280px 190px;animation:r 20s linear infinite} @keyframes r{to{transform:rotate(360deg)}}")

# 10 Multi-cloud encrypted links
cl = [(280,80,"AWS"),(120,280,"GCP"),(440,280,"AZURE")]
links = ""
for (a,b) in [(0,1),(1,2),(2,0)]:
    x1,y1,_=cl[a]; x2,y2,_=cl[b]; mx,my=(x1+x2)/2,(y1+y2)/2
    links += f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{DIM}" stroke-width="2.5"/>'
    links += f'<circle r="5" fill="{G}"><animateMotion dur="3.5s" repeatCount="indefinite" path="M{x1},{y1} L{x2},{y2}"/></circle>'
    links += f'<circle cx="{mx}" cy="{my}" r="15" fill="{BG}" stroke="{G}" stroke-width="1.5"/>{lock(mx,my-1,0.33)}'
nodes = "".join(f'<polygon points="{hexp(x,y,46)}" fill="{BG}" stroke="{G}" stroke-width="3"/><text x="{x}" y="{y+5}" text-anchor="middle" class="m" style="font-size:15px;font-weight:700;fill:{WHITE};letter-spacing:1px">{n}</text>' for x,y,n in cl)
D["10-multicloud-mtls"] = frame(grid() + links + nodes +
    f'<text x="280" y="210" text-anchor="middle" class="m" style="font-size:13px;fill:{G};letter-spacing:2px">mTLS</text><text x="280" y="375" text-anchor="middle" class="lbl">MULTI-CLOUD · ENCRYPTED</text>',
    "AWS, GCP and Azure connected over encrypted links")

for k,v in D.items():
    open(os.path.join(out,k+".svg"),"w").write(v)
print(len(D))
