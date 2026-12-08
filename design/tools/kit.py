"""Small UI kit that writes ProKribs screens as .dc.html files (theme aware, brand colors)."""

THEME_METHOD = """
  pkTheme(mode) {
    const T = mode === 'Light' ? {
      bg: '#F5F6F8', bar: '#FFFFFF', card: '#FFFFFF', card2: '#EEF0F3', fill: '#E3E6EA', line: '#DDE1E6', divider: '#ECEEF1',
      text: '#0A0B0D', muted: '#5A616C', accent: '#268EF1', 'on-accent': '#000000', 'accent-text': '#1765B3',
      'accent-soft': '#E3F0FD', success: '#18774A', 'success-soft': '#E2F5EA', warning: '#985700', 'warning-soft': '#FFF1DD',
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

ICON = {
    "back": '<path d="M15 18l-6-6 6-6"></path>',
    "close": '<path d="M6 6l12 12M18 6L6 18"></path>',
    "chev": '<path d="M9 6l6 6-6 6"></path>',
    "check": '<path d="M5 12l5 5 9-10"></path>',
    "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"></path>',
    "lock": '<rect x="5" y="11" width="14" height="10" rx="2"></rect><path d="M8 11V8a4 4 0 0 1 8 0v3"></path>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"></rect><path d="M3 7l9 6 9-6"></path>',
    "phone": '<rect x="7" y="2" width="10" height="20" rx="2"></rect><path d="M11 18h2"></path>',
    "laptop": '<rect x="4" y="5" width="16" height="11" rx="1.5"></rect><path d="M2 19h20"></path>',
    "alert": '<path d="M12 3l10 18H2z"></path><path d="M12 10v5M12 18h.01"></path>',
    "clock": '<circle cx="12" cy="12" r="9"></circle><path d="M12 7v5l3 2"></path>',
    "user": '<circle cx="12" cy="8" r="4"></circle><path d="M4 21a8 8 0 0 1 16 0"></path>',
    "team": '<circle cx="9" cy="8" r="3"></circle><circle cx="17" cy="9" r="2.5"></circle><path d="M3 20a6 6 0 0 1 12 0M15 20a4.5 4.5 0 0 1 6-4"></path>',
    "doc": '<path d="M6 3h9l4 4v14H6z"></path><path d="M9 12h7M9 16h5"></path>',
    "upload": '<path d="M12 16V4M7 9l5-5 5 5M4 20h16"></path>',
    "camera": '<path d="M4 8h3l2-3h6l2 3h3v11H4z"></path><circle cx="12" cy="13" r="3.5"></circle>',
    "home": '<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1z"></path>',
    "key": '<circle cx="8" cy="15" r="4"></circle><path d="M11 12l9-9M17 6l3 3"></path>',
    "wifi": '<path d="M2 9a15 15 0 0 1 20 0M5 12.5a10 10 0 0 1 14 0M8.5 16a5 5 0 0 1 7 0M12 19.5h.01"></path>',
    "car": '<path d="M5 16h14M6 16l1.5-5h9L18 16M5 16v3M19 16v3"></path>',
    "card": '<rect x="3" y="6" width="18" height="13" rx="2"></rect><path d="M3 10h18"></path>',
    "refresh": '<path d="M20 11a8 8 0 1 0-2.3 5.7M20 4v7h-7"></path>',
    "bell": '<path d="M18 8a6 6 0 0 0-12 0c0 7-3 9-3 9h18s-3-2-3-9M13.7 21a2 2 0 0 1-3.4 0"></path>',
    "search": '<circle cx="11" cy="11" r="7"></circle><path d="M20 20l-4-4"></path>',
    "trash": '<path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13"></path>',
    "flag": '<path d="M5 21V4M5 4h11l-2 4 2 4H5"></path>',
    "swap": '<path d="M7 7h11l-3-3M17 17H6l3 3"></path>',
    "water": '<path d="M12 3s6 7 6 11a6 6 0 0 1-12 0c0-4 6-11 6-11z"></path>',
    "bolt": '<path d="M13 2L4 14h7l-1 8 9-12h-7z"></path>',
    "wrench": '<path d="M14 6a4 4 0 0 0 5 5L11 19a2.8 2.8 0 0 1-4-4z"></path>',
    "offline": '<path d="M2 9a15 15 0 0 1 20 0M5 12.5a10 10 0 0 1 14 0M8.5 16a5 5 0 0 1 7 0M3 3l18 18"></path>',
    "list": '<path d="M9 6h11M9 12h11M9 18h11M4 6h.01M4 12h.01M4 18h.01"></path>',
    "grid": '<rect x="4" y="4" width="7" height="7"></rect><rect x="13" y="4" width="7" height="7"></rect><rect x="4" y="13" width="7" height="7"></rect><rect x="13" y="13" width="7" height="7"></rect>',
    "dollar": '<path d="M12 3v18M16 7.5c0-1.9-1.8-3-4-3s-4 1.1-4 3 1.8 2.6 4 3 4 1.1 4 3-1.8 3-4 3-4-1.1-4-3"></path>',
    "star": '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"></path>',
    "faceid": '<path d="M4 8V5a1 1 0 0 1 1-1h3M16 4h3a1 1 0 0 1 1 1v3M20 16v3a1 1 0 0 1-1 1h-3M8 20H5a1 1 0 0 1-1-1v-3M9 9v1M15 9v1M12 9v4h-1M9.5 16a4 4 0 0 0 5 0"></path>',
}

TONE = {  # (text color var, soft bg var)
    "accent": ("accent-text", "accent-soft"), "success": ("success", "success-soft"),
    "warning": ("warning", "warning-soft"), "danger": ("danger", "danger-soft"), "muted": ("muted", "card2"),
}


def icon(name, size=20, color="currentColor", sw=2):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[name]}</svg>')


def topbar(title=None, back=None, close=None, right=""):
    btn = ""
    target = back or close
    if target:
        btn = (f'<a href="{target}.dc.html" aria-label="{"Back" if back else "Close"}" style="width: 44px; height: 44px; border-radius: 12px; '
               f'background: var(--pk-card); border: 1px solid var(--pk-line); display: flex; align-items: center; justify-content: center; '
               f'color: var(--pk-text); flex-shrink: 0">{icon("back" if back else "close")}</a>')
    t = (f'<h1 style="margin: 0; flex: 1; font-family: Outfit, Inter, sans-serif; font-weight: 700; letter-spacing: -0.5px; font-size: 24px; line-height: 1.15">{title}</h1>'
         if title else '<div style="flex: 1"></div>')
    return f'<div style="display: flex; align-items: center; gap: 12px">{btn}{t}{right}</div>'


def hero(icon_name, tone="accent", size=64):
    t, s = TONE[tone]
    return (f'<div style="width: {size}px; height: {size}px; border-radius: 20px; background: var(--pk-{s}); color: var(--pk-{t}); '
            f'display: flex; align-items: center; justify-content: center; flex-shrink: 0">{icon(icon_name, size // 2)}</div>')


def h1(text, size=30):
    return (f'<h1 style="margin: 0; font-family: Outfit, Inter, sans-serif; font-weight: 700; letter-spacing: -0.5px; '
            f'font-size: {size}px; line-height: 1.1">{text}</h1>')


def p(text, size=15, muted=True, extra=""):
    c = "var(--pk-muted)" if muted else "var(--pk-text)"
    return f'<p style="margin: 0; font-size: {size}px; line-height: 1.5; color: {c}{extra}">{text}</p>'


def label(text):
    return (f'<div style="font-size: 12px; font-weight: 600; letter-spacing: 1px; text-transform: uppercase; '
            f'color: var(--pk-muted)">{text}</div>')


def card(inner, pad="0 16px", border=True, extra=""):
    b = "border: 1px solid var(--pk-line); " if border else ""
    return (f'<div style="display: flex; flex-direction: column; border-radius: 16px; background: var(--pk-card); {b}'
            f'padding: {pad}{extra}">{inner}</div>')


def rows(items):
    """items: list of (label, value, opts dict) -> divided rows inside a card."""
    out = []
    for i, it in enumerate(items):
        lab, val = it[0], it[1]
        o = it[2] if len(it) > 2 else {}
        border = "" if i == len(items) - 1 else "border-bottom: 1px solid var(--pk-divider); "
        tone = o.get("tone")
        vc = f'var(--pk-{TONE[tone][0]})' if tone else "var(--pk-muted)"
        sub = f'<span style="font-size: 12px; color: var(--pk-muted)">{o["sub"]}</span>' if o.get("sub") else ""
        lead = ""
        if o.get("icon"):
            lead = (f'<div style="width: 36px; height: 36px; border-radius: 10px; background: var(--pk-card2); color: var(--pk-text); '
                    f'display: flex; align-items: center; justify-content: center; flex-shrink: 0">{icon(o["icon"], 18)}</div>')
        chev = icon("chev", 16, "var(--pk-muted)") if o.get("href") else ""
        inner = (f'{lead}<span style="flex: 1; display: flex; flex-direction: column; gap: 2px; min-width: 0">'
                 f'<span style="font-size: 14px; color: var(--pk-{o.get("labeltone", "text")})">{lab}</span>{sub}</span>'
                 f'<span style="font-size: 13px; color: {vc}; text-align: right">{val}</span>{chev}')
        style = f'display: flex; align-items: center; gap: 12px; min-height: 46px; padding: 6px 0; {border}color: var(--pk-text)'
        if o.get("href"):
            out.append(f'<a href="{o["href"]}.dc.html" style="{style}">{inner}</a>')
        else:
            out.append(f'<div style="{style}">{inner}</div>')
    return card("".join(out))


def button(text, href=None, kind="primary", icon_name=None, onclick=None):
    styles = {
        "primary": "background: var(--pk-accent); color: var(--pk-on-accent); border: 0",
        "secondary": "background: transparent; color: var(--pk-text); border: 1px solid var(--pk-line)",
        "danger": "background: var(--pk-danger); color: var(--pk-bg); border: 0",
        "disabled": "background: var(--pk-fill); color: var(--pk-muted); border: 0",
        "ghost": "background: transparent; color: var(--pk-accent-text); border: 0",
    }
    ic = icon(icon_name, 18) if icon_name else ""
    st = (f'display: flex; align-items: center; justify-content: center; gap: 8px; height: 54px; border-radius: 14px; '
          f'{styles[kind]}; font: 700 16px Inter, sans-serif; box-sizing: border-box; width: 100%')
    if kind == "disabled":
        return f'<button type="button" disabled style="{st}">{text}</button>'
    if href:
        return f'<a href="{href}.dc.html" style="{st}">{ic}{text}</a>'
    oc = f' onClick="{{{{{onclick}}}}}"' if onclick else ""
    return f'<button type="button"{oc} style="{st}">{ic}{text}</button>'


def footer(*btns, note=None):
    n = (f'<div style="display: flex; align-items: center; justify-content: center; gap: 6px; font-size: 12px; color: var(--pk-muted); text-align: center">{note}</div>'
         if note else "")
    return (f'<div style="margin-top: auto; display: flex; flex-direction: column; gap: 10px">{"".join(btns)}{n}</div>')


def banner(title, text, tone="accent", icon_name="shield"):
    t, s = TONE[tone]
    return (f'<div style="display: flex; gap: 12px; padding: 14px; border-radius: 14px; background: var(--pk-{s})">'
            f'<div style="color: var(--pk-{t}); flex-shrink: 0">{icon(icon_name, 20)}</div>'
            f'<div style="display: flex; flex-direction: column; gap: 3px"><div style="font-size: 14px; font-weight: 600; color: var(--pk-text)">{title}</div>'
            f'<div style="font-size: 13px; line-height: 1.45; color: var(--pk-muted)">{text}</div></div></div>')


def pill(text, tone="accent"):
    t, s = TONE[tone]
    return (f'<span style="display: inline-flex; align-self: flex-start; align-items: center; height: 26px; padding: 0 10px; border-radius: 999px; '
            f'background: var(--pk-{s}); color: var(--pk-{t}); font-size: 12px; font-weight: 600">{text}</span>')


def field(lab, value="", kind="text", placeholder="", error=None):
    border = "var(--pk-danger)" if error else "var(--pk-line)"
    err = f'<span style="font-size: 12px; color: var(--pk-danger)">{error}</span>' if error else ""
    ph = f' placeholder="{placeholder}"' if placeholder else ""
    return (f'<label style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; color: var(--pk-muted)">{lab}'
            f'<input type="{kind}" value="{value}"{ph} style="height: 50px; border-radius: 12px; border: 1px solid {border}; background: var(--pk-card); '
            f'color: var(--pk-text); padding: 0 14px; font: 500 16px Inter, sans-serif; min-width: 0">{err}</label>')


def textarea(lab, value="", placeholder="", h=96):
    return (f'<label style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; color: var(--pk-muted)">{lab}'
            f'<textarea placeholder="{placeholder}" style="height: {h}px; border-radius: 12px; border: 1px solid var(--pk-line); background: var(--pk-card); '
            f'color: var(--pk-text); padding: 12px; font: 400 15px Inter, sans-serif; resize: none">{value}</textarea></label>')


def select(lab, options):
    opts = "".join(f"<option>{o}</option>" for o in options)
    return (f'<label style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; color: var(--pk-muted)">{lab}'
            f'<select style="height: 50px; border-radius: 12px; border: 1px solid var(--pk-line); background: var(--pk-card); color: var(--pk-text); '
            f'padding: 0 12px; font: 500 15px Inter, sans-serif">{opts}</select></label>')


def otp(filled, active=None, n=6):
    cells = []
    for i in range(n):
        v = filled[i] if i < len(filled) else ""
        b = "2px solid var(--pk-accent)" if i == (active if active is not None else len(filled)) else "1px solid var(--pk-line)"
        cells.append(f'<input aria-label="Digit {i + 1}" value="{v}" style="height: 58px; min-width: 0; border-radius: 12px; border: {b}; '
                     f'background: var(--pk-card); color: var(--pk-text); text-align: center; font: 700 24px Inter, sans-serif">')
    return f'<div style="display: grid; grid-template-columns: repeat({n}, minmax(0, 1fr)); gap: 8px">{"".join(cells)}</div>'


def choices(opts, selected=0, cols=1):
    """Radio-like option cards."""
    out = []
    for i, o in enumerate(opts):
        title, sub = (o if isinstance(o, tuple) else (o, ""))
        on = i == selected
        b = "2px solid var(--pk-accent)" if on else "1px solid var(--pk-line)"
        dot = ('<span style="width: 22px; height: 22px; border-radius: 50%; border: 2px solid var(--pk-accent); display: flex; align-items: center; justify-content: center; flex-shrink: 0">'
               '<span style="width: 10px; height: 10px; border-radius: 50%; background: var(--pk-accent)"></span></span>') if on else \
              '<span style="width: 22px; height: 22px; border-radius: 50%; border: 2px solid var(--pk-line); box-sizing: border-box; flex-shrink: 0"></span>'
        s = f'<span style="font-size: 12px; color: var(--pk-muted); line-height: 1.4">{sub}</span>' if sub else ""
        out.append(f'<button type="button" style="display: flex; align-items: center; gap: 12px; padding: 12px 14px; border-radius: 14px; border: {b}; '
                   f'background: var(--pk-card); color: var(--pk-text); text-align: left; font: 500 14px Inter, sans-serif">{dot}'
                   f'<span style="display: flex; flex-direction: column; gap: 2px">{title}{s}</span></button>')
    return f'<div style="display: grid; grid-template-columns: repeat({cols}, minmax(0, 1fr)); gap: 8px">{"".join(out)}</div>'


def photos(n, add=0, h=88, cols=3, labels=None):
    out = []
    for i in range(n):
        lab = labels[i] if labels and i < len(labels) else ""
        out.append(f'<div style="height: {h}px; border-radius: 12px; background: var(--pk-card2); border: 1px solid var(--pk-line); display: flex; '
                   f'align-items: flex-end; padding: 6px 8px; box-sizing: border-box; font-size: 11px; color: var(--pk-muted)">{lab}</div>')
    for i in range(add):
        out.append(f'<button type="button" aria-label="Add photo" style="height: {h}px; border-radius: 12px; border: 1px dashed var(--pk-accent); '
                   f'background: transparent; color: var(--pk-accent-text); display: flex; align-items: center; justify-content: center">{icon("camera", 22)}</button>')
    return f'<div style="display: grid; grid-template-columns: repeat({cols}, minmax(0, 1fr)); gap: 8px">{"".join(out)}</div>'


def timeline(steps):
    """steps: list of (title, sub, state) state in done|now|todo."""
    out = []
    for i, (t, s, st) in enumerate(steps):
        last = i == len(steps) - 1
        if st == "done":
            dot = (f'<div style="width: 22px; height: 22px; border-radius: 50%; background: var(--pk-success); color: var(--pk-bg); display: flex; align-items: center; justify-content: center">{icon("check", 12, sw=3)}</div>')
        elif st == "now":
            dot = '<div style="width: 22px; height: 22px; border-radius: 50%; border: 3px solid var(--pk-accent); box-sizing: border-box"></div>'
        else:
            dot = '<div style="width: 22px; height: 22px; border-radius: 50%; background: var(--pk-fill)"></div>'
        line = "" if last else '<div style="width: 2px; flex: 1; background: var(--pk-line); margin-top: 4px"></div>'
        tc = "var(--pk-text)" if st != "todo" else "var(--pk-muted)"
        out.append(f'<div style="display: flex; gap: 14px"><div style="display: flex; flex-direction: column; align-items: center">{dot}{line}</div>'
                   f'<div style="display: flex; flex-direction: column; gap: 2px; padding-bottom: {0 if last else 14}px"><div style="font-weight: 600; font-size: 14px; color: {tc}">{t}</div>'
                   f'<div style="font-size: 12px; color: var(--pk-muted)">{s}</div></div></div>')
    return card("".join(out), pad="16px")


def toggle(on=True):
    bg = "var(--pk-accent)" if on else "var(--pk-fill)"
    pos = "right: 3px" if on else "left: 3px"
    return (f'<div role="img" aria-label="{"On" if on else "Off"}" style="width: 50px; height: 30px; border-radius: 15px; background: {bg}; position: relative; flex-shrink: 0">'
            f'<div style="position: absolute; {pos}; top: 3px; width: 24px; height: 24px; border-radius: 50%; background: var(--pk-knob)"></div></div>')


def sheet_backdrop():
    return ""


def bullets(items, tone="accent"):
    t, s = TONE[tone]
    out = "".join(
        f'<li style="display: flex; gap: 10px; align-items: flex-start; font-size: 14px; line-height: 1.45"><span style="width: 20px; height: 20px; border-radius: 50%; background: var(--pk-{s}); color: var(--pk-{t}); display: flex; align-items: center; justify-content: center; flex-shrink: 0; margin-top: 1px">{icon("check", 11, sw=3)}</span><span>{x}</span></li>'
        for x in items)
    return f'<ul style="margin: 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: 10px">{out}</ul>'


def page(title, body, pad="56px 20px 30px", gap=16, js_vals="return {};", js_extra="", state=None, scroll=False):
    ctor = f"  constructor(p) {{ super(p); this.state = {state}; }}\n" if state else ""
    ov = "overflow: hidden; " if not scroll else ""
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@600;700;800&amp;family=Inter:wght@400;500;600;700&amp;display=swap" rel="stylesheet">
<style>body{{margin:0}}a{{color:var(--pk-accent-text);text-decoration:none}}a:hover{{opacity:0.85}}</style>
</helmet>
<div style="{{{{vars}}}} width: 390px; height: 844px; box-sizing: border-box; background: var(--pk-bg); color: var(--pk-text); font-family: Inter, system-ui, sans-serif; display: flex; flex-direction: column; padding: {pad}; gap: {gap}px; {ov}">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"theme":{{"editor":"enum","options":["Dark","Light"],"default":"Dark"}},"$preview":{{"width":390,"height":844}}}}'>
class Component extends DCLogic {{
{ctor}{THEME_METHOD}
  pkVals() {{
    {js_vals}
  }}
{js_extra}}}
</script>
</body>
</html>
'''
