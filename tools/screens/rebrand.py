"""Rebrand ProKribs design screens: gold palette -> logo black/blue/white, with Dark and Light themes."""
import re
import sys
from pathlib import Path

SRC, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

V = lambda t: f"var(--pk-{t})"

BG = {"0E1116": "bg", "12161C": "bar", "171B22": "card", "1E232C": "card2", "2A303B": "fill",
      "232833": "divider", "E8B24A": "accent", "3A2E14": "accent-soft", "13243A": "accent-soft",
      "16352A": "success-soft", "3A2A14": "warning-soft", "3A1A1A": "danger-soft", "151A21": "card",
      "5FD3A0": "success", "7FB2FF": "accent-text", "F4F2EE": "text"}
COLOR = {"F4F2EE": "text", "A3A9B4": "muted", "0E1116": "on-accent", "E8B24A": "accent-text",
         "7FB2FF": "accent-text", "5FD3A0": "success", "F0A35E": "warning", "FFB4A8": "danger"}
BORDER = {"2A303B": "line", "232833": "divider", "E8B24A": "accent", "7FB2FF": "accent-text"}
STROKE = {"E8B24A": "accent-text", "7FB2FF": "accent-text", "A3A9B4": "muted", "5FD3A0": "success",
          "F4F2EE": "text"}
JS = {"E8B24A": "accent", "0E1116": "on-accent", "F4F2EE": "text", "2A303B": "fill", "1E232C": "card2",
      "232833": "divider", "16352A": "success-soft", "5FD3A0": "success", "3A2E14": "accent-soft",
      "13243A": "accent-soft", "7FB2FF": "accent-text", "3A404B": "star-off", "A3A9B4": "muted"}

HEX = re.compile(r"#([0-9A-Fa-f]{6})\b")


def sub_hex(val, table, where):
    def f(m):
        h = m.group(1).upper()
        if h in table:
            return V(table[h])
        print(f"  UNMAPPED {h} in {where}")
        return m.group(0)
    return HEX.sub(f, val)


def fix_style(style, fname):
    # special: knob of a toggle sits on the accent track
    style = style.replace("border-radius: 50%; background: #0E1116", "border-radius: 50%; background: " + V("knob"))
    out = []
    for decl in style.split(";"):
        if ":" not in decl or "#" not in decl:
            out.append(decl)
            continue
        prop, val = decl.split(":", 1)
        p = prop.strip().lower()
        if p in ("background", "background-color"):
            val = sub_hex(val, BG, fname + " " + p)
        elif p == "color":
            val = sub_hex(val, COLOR, fname + " " + p)
        elif p.startswith("border") or p == "outline":
            val = sub_hex(val, BORDER, fname + " " + p)
        elif p == "accent-color":
            val = sub_hex(val, {"E8B24A": "accent"}, fname)
        out.append(prop + ":" + val)
    style = ";".join(out)
    # Barlow headings -> Outfit, mixed case, slightly smaller
    if "Barlow Condensed" in style:
        style = style.replace("'Barlow Condensed', sans-serif", "Outfit, Inter, sans-serif")
        style = re.sub(r";\s*text-transform:\s*uppercase", "", style)
        style = style.replace("font-weight: 700", "font-weight: 700; letter-spacing: -0.5px")
        style = re.sub(r"font-size:\s*(\d+)px", lambda m: f"font-size: {round(int(m.group(1)) * 0.8)}px", style)
    return style


THEME_METHOD = """
  pkTheme(mode) {
    const T = mode === 'Light' ? {
      bg: '#F5F6F8', bar: '#FFFFFF', card: '#FFFFFF', card2: '#EEF0F3', fill: '#E3E6EA', line: '#DDE1E6', divider: '#ECEEF1',
      text: '#0A0B0D', muted: '#5A616C', accent: '#268EF1', 'on-accent': '#000000', 'accent-text': '#1A6FC4',
      'accent-soft': '#E3F0FD', success: '#1F8A55', 'success-soft': '#E2F5EA', warning: '#A65F00', 'warning-soft': '#FFF1DD',
      danger: '#C0392B', 'danger-soft': '#FDE7E4', knob: '#FFFFFF', 'star-off': '#D5D9DF', overlay: 'rgba(255,255,255,0.92)'
    } : {
      bg: '#0A0B0D', bar: '#101215', card: '#16181C', card2: '#1E2126', fill: '#2A2E35', line: '#2A2E35', divider: '#22252B',
      text: '#F5F7FA', muted: '#A1A8B3', accent: '#268EF1', 'on-accent': '#000000', 'accent-text': '#5AAAF5',
      'accent-soft': '#10233A', success: '#5FD3A0', 'success-soft': '#12301F', warning: '#F5A54A', 'warning-soft': '#3A2810',
      danger: '#FF8A80', 'danger-soft': '#3A1616', knob: '#0A0B0D', 'star-off': '#3A3F48', overlay: 'rgba(10,11,13,0.82)'
    };
    return Object.keys(T).map((k) => '--pk-' + k + ': ' + T[k]).join('; ') + ';';
  }
  pkLogo(mode) {
    return mode === 'Light' ? '/_blob/fa52c3e041f2a51a5a4ad20dafd9c2fc' : '/_blob/2cfa99538905ecb4e6ce2ff6a087981a';
  }
  renderVals() {
    const mode = this.props.theme ?? 'Dark';
    const v = this.pkVals() || {};
    v.vars = this.pkTheme(mode);
    v.logo = this.pkLogo(mode);
    return v;
  }
"""

HELMET_OLD = "<style>body{margin:0}a{color:#E8B24A;text-decoration:none}a:hover{color:#F3C873}</style>"
HELMET_NEW = "<style>body{margin:0}a{color:var(--pk-accent-text);text-decoration:none}a:hover{opacity:0.85}</style>"
FONT_OLD = "family=Barlow+Condensed:wght@600;700&amp;"
FONT_NEW = "family=Outfit:wght@600;700;800&amp;"

for path in sorted(SRC.glob("*.dc.html")):
    name = path.name
    if name in ("HomeLight.dc.html", "ListingLight.dc.html"):
        continue
    print(name)
    s = path.read_text()
    s = s.replace(HELMET_OLD, HELMET_NEW).replace(FONT_OLD, FONT_NEW)
    # split markup / script
    head, script = s.split('<script type="text/x-dc"', 1)
    # map special Search map pills (light chip with dark text) -> inverted text/bg
    head = head.replace("background: #F4F2EE; color: #0E1116", "background: " + V("text") + "; color: " + V("bg"))
    head = re.sub(r'style="([^"]*)"', lambda m: 'style="' + fix_style(m.group(1), name) + '"', head)
    head = re.sub(r'(stroke|fill)="#([0-9A-Fa-f]{6})"',
                  lambda m: f'{m.group(1)}="{sub_hex("#" + m.group(2), STROKE, name + " svg")}"', head)
    head = head.replace("rgba(14,17,22,0.8)", V("overlay")).replace("rgba(14,17,22,0.85)", V("overlay"))
    head = head.replace("rgba(232,178,74,0.12)", "rgba(38,142,241,0.14)").replace("rgba(232,178,74,0.5)", "rgba(38,142,241,0.55)")
    head = head.replace("rgba(14,17,22,0.12)", "rgba(0,0,0,0.12)")
    head = head.replace("{{accent}}", V("accent"))
    # theme vars on the root element
    head = head.replace('<div style="width: 390px;', '<div style="{{vars}} width: 390px;', 1)
    for m in HEX.finditer(head):
        print("  LEFT in markup:", m.group(0))
    # script: JS color strings -> css vars, add theme prop and methods
    script = re.sub(r"'#([0-9A-Fa-f]{6})'", lambda m: "'" + sub_hex("#" + m.group(1), JS, name + " js") + "'", script)
    script = script.replace("'1px solid #232833'", "'1px solid " + V("divider") + "'")
    script = script.replace('"accent":{"editor":"color","default":"#E8B24A","options":["#E8B24A","#7FB2FF","#5FD3A0"]},', "")
    script = script.replace("data-props='{", "data-props='{\"theme\":{\"editor\":\"enum\",\"options\":[\"Dark\",\"Light\"],\"default\":\"Dark\"},", 1)
    if name != "Appearance.dc.html":
        script = re.sub(r"renderVals\(\)\s*\{", "pkVals() {", script, count=1)
        script = script.replace("this.props.accent ?? '" + V("accent") + "'", "'" + V("accent") + "'")
        script = re.sub(r"(class Component extends DCLogic \{)", r"\1" + THEME_METHOD.replace("\\", "\\\\"), script, count=1)
    for m in HEX.finditer(script):
        if name != "Appearance.dc.html":
            print("  LEFT in script:", m.group(0))
    (OUT / name).write_text(head + '<script type="text/x-dc"' + script)
