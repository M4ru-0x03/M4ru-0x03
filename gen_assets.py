"""Generates the SVG assets for the GitHub profile README (muted slate + one teal accent)."""
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "profile")
BG, CARD, LINE, TXT, MUT, ACC, ACC2 = "#0d1117", "#10151c", "#222b36", "#e6edf3", "#7d8896", "#6fb3a8", "#8aa4c8"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
SANS = "-apple-system,Segoe UI,Helvetica,Arial,sans-serif"

def save(name, w, h, body):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">{body}</svg>'
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(svg)

# header
code = [("const","nathan"),]
rows = [("focus", '"vulnerability research"'), ("role", '"cybersecurity analyst"'), ("side", '"blue team"'),
        ("disclosed", '"14 CVEs"'), ("stack", '["php", "python"]')]
code_svg = "".join(f'<text x="672" y="{104+i*20}" font-family="{MONO}" font-size="11"><tspan fill="{ACC2}">{k}</tspan><tspan fill="{MUT}">: </tspan><tspan fill="{TXT}">{v}</tspan><tspan fill="{MUT}">,</tspan></text>' for i,(k,v) in enumerate(rows))
save("header.svg", 880, 250, f'''
<rect width="880" height="250" rx="10" fill="{BG}" stroke="{LINE}"/>
<circle cx="30" cy="30" r="3" fill="{ACC}"/>
<text x="42" y="34" font-family="{MONO}" font-size="11" fill="{MUT}">~/M4ru-0x03 · online</text>
<text x="32" y="112" font-family="{SANS}" font-size="56" font-weight="800" fill="{TXT}">Nathan Lima</text>
<rect x="34" y="128" width="64" height="3" rx="1.5" fill="{ACC}"/>
<text x="32" y="162" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{ACC2}">CYBERSECURITY ANALYST  ·  VULNERABILITY RESEARCH  ·  BLUE TEAM</text>
<text x="32" y="196" font-family="{MONO}" font-size="13" fill="{TXT}"><tspan fill="{ACC}">&gt; </tspan>finding authorization bugs before attackers do</text>
<text x="32" y="226" font-family="{MONO}" font-size="10" letter-spacing="2" fill="{MUT}">APPSEC · VULN MANAGEMENT · SECURITY AUTOMATION · CLOUD</text>
<rect x="626" y="52" width="230" height="150" rx="8" fill="{CARD}" stroke="{LINE}"/>
<circle cx="666" cy="68" r="3.5" fill="#3a4350"/><circle cx="679" cy="68" r="3.5" fill="#3a4350"/><circle cx="692" cy="68" r="3.5" fill="#3a4350"/>
<text x="840" y="71" font-family="{MONO}" font-size="9" fill="{MUT}" text-anchor="end">nathan.ts</text>
{code_svg.replace('x="672"','x="642"')}
''')

def title(name, num, label):
    save(f"title-{name}.svg", 880, 44, f'''
<rect x="0" y="6" width="3" height="32" fill="{ACC}"/>
<text x="16" y="28" font-family="{MONO}" font-size="12" fill="{ACC}">{num}</text>
<text x="46" y="28" font-family="{MONO}" font-size="12" letter-spacing="2.5" fill="{TXT}">{label.upper()}</text>
<line x1="0" y1="43" x2="880" y2="43" stroke="{LINE}"/>''')
for n,(a,b) in {"about":("01","About"),"research":("02","Published research"),"projects":("03","Projects"),
                "stack":("04","Stack"),"contact":("05","Contact")}.items():
    title(n,a,b)

# about card
lines = ["Cybersecurity analyst focused on Blue Team operations, vulnerability management and security automation.",
         "On the side, I hunt vulnerabilities in open-source projects and report them responsibly:",
         "14 CVEs published in 2026, with a focus on authorization flaws."]
t = "".join(f'<text x="34" y="{46+i*26}" font-family="{SANS}" font-size="16" fill="{TXT}">{l}</text>' for i,l in enumerate(lines))
facts = [("FOCUS","Blue Team · vulnerability management · security automation"),("RESEARCH","Open-source AppSec · coordinated disclosure"),
         ("SHIPPED","14 CVEs · 9 projects · Dec 2026"),("LANGUAGES","Portuguese (native) · English")]
f = "".join(f'<text x="34" y="{160+i*30}" font-family="{MONO}" font-size="11" letter-spacing="2" fill="{ACC}">{k}</text><text x="190" y="{160+i*30}" font-family="{SANS}" font-size="14" fill="{TXT}">{v}</text>' for i,(k,v) in enumerate(facts))
save("about-card.svg", 880, 280, f'''
<rect x="0.5" y="0.5" width="879" height="279" rx="8" fill="{CARD}" stroke="{LINE}"/>
{t}<rect x="34" y="114" width="48" height="2" fill="{ACC}"/><line x1="34" y1="128" x2="846" y2="128" stroke="{LINE}"/>{f}''')

# project cards
def card(name, title_, sub, tags):
    tg = "".join(f'<text x="{20+i*0}" y="0"></text>' for i in range(0))
    x=20; tagsvg=""
    for tg_ in tags:
        w=len(tg_)*6.6+16
        tagsvg+=f'<rect x="{x}" y="104" width="{w:.0f}" height="20" rx="4" fill="none" stroke="{LINE}"/><text x="{x+8}" y="118" font-family="{MONO}" font-size="10" fill="{ACC2}">{tg_}</text>'
        x+=w+8
    save(f"project-{name}.svg", 430, 140, f'''
<rect x="0.5" y="0.5" width="429" height="139" rx="8" fill="{CARD}" stroke="{LINE}"/>
<rect x="0.5" y="0.5" width="3" height="139" fill="{ACC}"/>
<text x="20" y="36" font-family="{SANS}" font-size="17" font-weight="700" fill="{TXT}">{title_}</text>
<text x="20" y="62" font-family="{SANS}" font-size="12.5" fill="{MUT}">{sub[0]}</text>
<text x="20" y="80" font-family="{SANS}" font-size="12.5" fill="{MUT}">{sub[1]}</text>{tagsvg}''')
card("advisories","Security advisories",("Vulnerabilities I found and reported, with","CWE, CVSS and fixed version for each."),["CVE","GHSA","CWE"])
card("iac","secure-iac-pipeline-gcp",("Blocks cloud misconfigurations before deploy:","Terraform scanning in CI."),["Terraform","Checkov","OPA/Rego"])

save("footer.svg", 880, 60, f'''
<line x1="0" y1="10" x2="880" y2="10" stroke="{LINE}"/>
<text x="440" y="40" font-family="{MONO}" font-size="11" letter-spacing="3" text-anchor="middle" fill="{MUT}">DISCLOSE RESPONSIBLY · PATCH EARLY</text>''')
print("ok")
