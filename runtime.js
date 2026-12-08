// Minimal runtime for the exported ProKribs design screens.
// Renders the <x-dc> template with {{holes}}, <sc-for>, <sc-if>, events and state.
(function () {
  class DCLogic {
    constructor(props) { this.props = props || {}; this.state = {}; }
    setState(patch) {
      const next = typeof patch === 'function' ? patch(this.state) : patch;
      this.state = Object.assign({}, this.state, next);
      if (this.__render) this.__render();
    }
    forceUpdate() { if (this.__render) this.__render(); }
  }
  window.DCLogic = DCLogic;

  // Light or Dark: ?theme= in the URL, then the saved choice, then the device setting.
  window.pkTheme = function () {
    const q = (location.search.match(/[?&]theme=(Light|Dark)/i) || [])[1];
    if (q) return q[0].toUpperCase() + q.slice(1).toLowerCase();
    let saved = null;
    try { saved = localStorage.getItem('pk-theme'); } catch (e) { saved = null; }
    if (saved === 'Light' || saved === 'Dark') return saved;
    return window.matchMedia && window.matchMedia('(prefers-color-scheme: light)').matches ? 'Light' : 'Dark';
  };
  window.pkSetTheme = function (t) {
    try { localStorage.setItem('pk-theme', t); } catch (e) { /* private mode */ }
    location.reload();
  };
  document.documentElement.classList.add(window.pkTheme() === 'Light' ? 'pk-light' : 'pk-dark');

  const HOLE = /\{\{\s*([^}]+?)\s*\}\}/g;
  const WHOLE = /^\s*\{\{\s*([^}]+?)\s*\}\}\s*$/;

  function lookup(path, scope) {
    if (path === 'true') return true;
    if (path === 'false') return false;
    if (path === 'null') return null;
    if (/^-?\d+(\.\d+)?$/.test(path)) return Number(path);
    if (/^'.*'$|^".*"$/.test(path)) return path.slice(1, -1);
    let v = scope;
    for (const part of path.split('.')) {
      if (v == null) return undefined;
      v = v[part];
    }
    return v;
  }

  function interp(str, scope) {
    return str.replace(HOLE, (_, p) => {
      const v = lookup(p, scope);
      return v == null ? '' : String(v);
    });
  }

  function renderChildren(src, scope, out) {
    src.childNodes.forEach((n) => renderNode(n, scope, out));
  }

  function renderNode(node, scope, out) {
    if (node.nodeType === 3) {
      out.appendChild(document.createTextNode(interp(node.nodeValue, scope)));
      return;
    }
    if (node.nodeType !== 1) return;
    const tag = node.tagName.toLowerCase();
    if (tag === 'sc-for') {
      const list = lookup((node.getAttribute('list').match(WHOLE) || [])[1] || '', scope) || [];
      const as = node.getAttribute('as') || 'item';
      list.forEach((item, i) => {
        const s = Object.create(scope);
        s[as] = item;
        s.$index = i;
        renderChildren(node, s, out);
      });
      return;
    }
    if (tag === 'sc-if') {
      const v = lookup((node.getAttribute('value').match(WHOLE) || [])[1] || '', scope);
      if (v) renderChildren(node, scope, out);
      return;
    }
    const el = node.namespaceURI === 'http://www.w3.org/1999/xhtml'
      ? document.createElement(node.localName)
      : document.createElementNS(node.namespaceURI, node.localName);
    for (const attr of Array.from(node.attributes)) {
      const name = attr.name;
      const whole = attr.value.match(WHOLE);
      if (/^on[a-z]/i.test(name) && whole) {
        const fn = lookup(whole[1], scope);
        if (typeof fn === 'function') {
          let ev = name.slice(2).toLowerCase();
          if (ev === 'change' && (node.getAttribute('type') === 'checkbox' || tag === 'select')) ev = 'change';
          el.addEventListener(ev, (e) => fn(e));
          el.__pkh = 1;
        }
        continue;
      }
      if (name.startsWith('hint-')) continue;
      if ((name === 'checked' || name === 'disabled' || name === 'selected') && whole) {
        const v = lookup(whole[1], scope);
        if (v) el.setAttribute(name, '');
        el[name] = !!v;
        continue;
      }
      if (whole) {
        const v = lookup(whole[1], scope);
        if (v === false || v == null) continue;
        el.setAttribute(name, String(v));
      } else {
        el.setAttribute(name, interp(attr.value, scope));
      }
    }
    if (tag === 'template') return;
    renderChildren(node, scope, el);
    out.appendChild(el);
  }


  // Prototype wiring for buttons the screen template leaves without a handler.
  // window.PK_WIRE (written by design/tools/wire.py at build time) maps a button's
  // text to {go: 'Screen'} or {toast: 'message'}. Unmapped buttons that sit in a
  // row of sibling buttons act as a single choice (or {multi: true} to toggle);
  // "-" and "+" next to a number act as a stepper. Choices survive re-renders.
  const picked = {};
  function label(el) {
    return (el.getAttribute('aria-label') || el.textContent || '').replace(/\s+/g, ' ').trim();
  }
  function handled(el, root) {
    if (el.__pkh || el.closest('a[href]')) return true;
    for (let a = el.parentElement; a && a !== root; a = a.parentElement) if (a.__pkh) return true;
    return false;
  }
  function rule(el) {
    const W = window.PK_WIRE || {};
    const keys = Object.keys(W).sort((a, b) => b.length - a.length);
    const texts = [(el.textContent || '').replace(/\s+/g, ' ').trim(), (el.getAttribute('aria-label') || '').trim()];
    const k = keys.find((key) => texts.some((t) => t && t.startsWith(key)));
    return k ? W[k] : null;
  }
  window.pkToast = function (msg) {
    const frame = document.querySelector('x-dc > div');
    if (!frame) return;
    const old = frame.querySelector('.pk-toast');
    if (old) old.remove();
    const t = document.createElement('div');
    t.className = 'pk-toast';
    t.setAttribute('role', 'status');
    t.textContent = msg;
    frame.appendChild(t);
    setTimeout(() => t.classList.add('pk-toast-out'), 2200);
    setTimeout(() => t.remove(), 2600);
  };
  function go(screen) {
    location.href = screen + '.html' + (/[?&]theme=/.test(location.search) ? location.search : '');
  }

  // A choice group's selected look comes from the sibling the design shows as
  // selected (the one using the accent color); its unselected look from one that
  // does not. Only color, border and background properties are copied, child by
  // child, so each button keeps its own text and layout.
  const LOOK = /^(border(?!-radius)|background|color$|box-shadow|outline|opacity)/;
  function decls(st) {
    return (st || '').split(';').map((d) => d.trim()).filter(Boolean).map((d) => {
      const i = d.indexOf(':');
      return [d.slice(0, i).trim().toLowerCase(), d.slice(i + 1).trim()];
    });
  }
  const ATTRS = ['fill', 'stroke'];
  const groups = new WeakMap();
  function groupOf(sibs) {
    const parent = sibs[0].parentElement;
    if (groups.has(parent) && groups.get(parent).n === sibs.length) return groups.get(parent);
    const accent = (c) => /--pk-accent\b|--pk-accent\)/.test(c.getAttribute('style') || '');
    const sel = sibs.filter(accent);
    let on, off;
    if (sel.length && sel.length < sibs.length) {
      on = sel[0].cloneNode(true);
      off = sibs.find((c) => !accent(c)).cloneNode(true);
    } else {
      off = sibs[0].cloneNode(true);
      on = sibs[0].cloneNode(true);
      on.style.outline = '2px solid var(--pk-accent)';
      on.style.outlineOffset = '-2px';
    }
    const g = { on, off, n: sibs.length };
    groups.set(parent, g);
    return g;
  }
  function look(el, model) {
    if (!model || !model.getAttribute) return;
    const keep = decls(el.getAttribute('style')).filter(([p]) => !LOOK.test(p));
    const take = decls(model.getAttribute('style')).filter(([p]) => LOOK.test(p));
    const st = keep.concat(take).map(([p, v]) => p + ': ' + v).join('; ');
    if (st) el.setAttribute('style', st); else el.removeAttribute('style');
    ATTRS.forEach((a) => { if (model.hasAttribute(a)) el.setAttribute(a, model.getAttribute(a)); });
    const a = Array.from(el.children), b = Array.from(model.children);
    if (a.length !== b.length) return;
    a.forEach((c, i) => {
      const m = b[i];
      const bare = !c.textContent.trim() && !m.textContent.trim();
      if (c.tagName === m.tagName && c.children.length === m.children.length) look(c, m);
      else if (bare) c.replaceWith(m.cloneNode(true)); // decorative marks such as a radio dot
    });
  }
  function isOn(el, g) {
    const v = (m) => decls(m.getAttribute('style')).filter(([p]) => LOOK.test(p)).map((d) => d.join(':')).join('|');
    return v(el) === v(g.on) && v(g.on) !== v(g.off);
  }

  function wire(root) {
    const btns = Array.from(root.querySelectorAll('button, [role=button]')).filter((el) => !el.disabled && !handled(el, root));
    btns.forEach((el, idx) => {
      const text = label(el);
      const r = rule(el);
      const shown = (el.textContent || '').trim();
      const sibs = el.parentElement ? Array.from(el.parentElement.children).filter((c) => btns.includes(c)) : [];
      el.style.cursor = 'pointer';
      el.dataset.pkWired = r ? (r.go ? 'go' : r.toast ? 'toast' : 'choice') : '';
      if (r && r.go) { el.addEventListener('click', () => go(r.go)); return; }
      if (r && r.toast) { el.addEventListener('click', () => window.pkToast(r.toast)); return; }
      if ((shown === '-' || shown === '+' || shown === '−') && el.parentElement) {
        const num = Array.from(el.parentElement.children).find((c) => c !== el && /^\d+$/.test(c.textContent.trim()));
        if (num) {
          el.dataset.pkWired = 'stepper';
          el.addEventListener('click', () => { const v = parseInt(num.textContent, 10) + (shown === '+' ? 1 : -1); num.textContent = String(Math.max(0, v)); });
          return;
        }
      }
      if (sibs.length >= 2) {
        el.dataset.pkWired = 'choice';
        const multi = r && r.multi;
        const g = groupOf(sibs);
        const key = idx + ':' + text;
        if (picked[key] !== undefined) look(el, picked[key] ? g.on : g.off);
        el.setAttribute('aria-pressed', isOn(el, g) ? 'true' : 'false');
        el.addEventListener('click', () => {
          const next = multi ? el.getAttribute('aria-pressed') !== 'true' : true;
          if (!multi) {
            sibs.forEach((c) => {
              if (c === el) return;
              look(c, g.off); c.setAttribute('aria-pressed', 'false');
              picked[btns.indexOf(c) + ':' + label(c)] = false;
            });
          }
          look(el, next ? g.on : g.off);
          el.setAttribute('aria-pressed', next ? 'true' : 'false');
          picked[key] = next;
        });
        return;
      }
      el.dataset.pkWired = 'missing';
    });
  }

  function boot() {
    const host = document.querySelector('x-dc');
    if (!host) return;
    const helmet = host.querySelector('helmet');
    if (helmet) {
      Array.from(helmet.childNodes).forEach((n) => document.head.appendChild(n));
      helmet.remove();
    }
    const tpl = document.createElement('div');
    while (host.firstChild) tpl.appendChild(host.firstChild);

    const scriptEl = document.querySelector('script[data-dc-script]');
    let props = {};
    try { props = JSON.parse(scriptEl.getAttribute('data-props') || '{}'); } catch (e) { props = {}; }
    const defaults = {};
    Object.keys(props).forEach((k) => { if (k[0] !== '$' && props[k] && 'default' in props[k]) defaults[k] = props[k].default; });
    if ('theme' in props) defaults.theme = window.pkTheme();
    const Component = new Function('DCLogic', scriptEl.textContent + '\nreturn Component;')(DCLogic);
    const inst = new Component(defaults);
    if (!inst.props) inst.props = defaults;

    inst.__render = function () {
      const vals = inst.renderVals ? inst.renderVals() : {};
      // keep keyboard focus and caret in text fields across re-renders
      const fields = () => Array.from(host.querySelectorAll('input, textarea, select'));
      const ae = document.activeElement;
      const fi = ae && host.contains(ae) ? fields().indexOf(ae) : -1;
      const caret = fi >= 0 && typeof ae.selectionStart === 'number' ? [ae.selectionStart, ae.selectionEnd] : null;
      const frag = document.createDocumentFragment();
      renderChildren(tpl, vals, frag);
      host.replaceChildren(frag);
      if (fi >= 0) {
        const el = fields()[fi];
        if (el) { el.focus(); if (caret && el.setSelectionRange) { try { el.setSelectionRange(caret[0], caret[1]); } catch (e) { /* not a text input */ } } }
      }
    };
    const render0 = inst.__render;
    inst.__render = function () { render0(); wire(host); };
    inst.__render();
    host.style.visibility = 'visible';
    if (inst.componentDidMount) inst.componentDidMount();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
