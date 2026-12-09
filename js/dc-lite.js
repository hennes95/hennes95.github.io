/* dc-lite: a tiny runtime for the portfolio's design-canvas templates.
   Supports {{ path }} holes in text and attributes, on* event attributes,
   <sc-for list as> and <sc-if value>, and a DCLogic base with setState. */
(function () {
  var HOLE = /\{\{\s*([^}]+?)\s*\}\}/g;
  var EVT = { onclick: 'click', onmouseenter: 'mouseenter', onmouseleave: 'mouseleave', onmousemove: 'mousemove', onfocus: 'focus', onblur: 'blur', onkeydown: 'keydown' };

  function get(scope, path) {
    if (path === 'true') return true;
    if (path === 'false') return false;
    var parts = path.split('.'), v = scope;
    for (var i = 0; i < parts.length; i++) { if (v == null) return undefined; v = v[parts[i]]; }
    return v;
  }
  function fill(str, scope) {
    return str.replace(HOLE, function (_, p) { var v = get(scope, p); return v == null ? '' : String(v); });
  }

  // Compile a DOM subtree into a list of binding updaters.
  function compile(root, binds) {
    var walker = [root];
    while (walker.length) {
      var node = walker.pop();
      if (node.nodeType === 3) {
        if (node.nodeValue.indexOf('{{') >= 0) (function (n, tpl) {
          var last; binds.push(function (sc) { var v = fill(tpl, sc); if (v !== last) { n.nodeValue = v; last = v; } });
        })(node, node.nodeValue);
        continue;
      }
      if (node.nodeType !== 1) continue;
      var tag = node.tagName.toLowerCase();
      if (tag === 'sc-for') { bindFor(node, binds); continue; }
      if (tag === 'sc-if') { bindIf(node, binds); continue; }
      var attrs = Array.prototype.slice.call(node.attributes);
      attrs.forEach(function (a) {
        var name = a.name.toLowerCase();
        if (EVT[name]) {
          var m = /^\s*\{\{\s*([^}]+?)\s*\}\}\s*$/.exec(a.value);
          node.removeAttribute(a.name);
          if (!m) return;
          var holder = { fn: null };
          node.addEventListener(EVT[name], function (e) { if (typeof holder.fn === 'function') holder.fn(e); });
          binds.push(function (sc) { holder.fn = get(sc, m[1]); });
        } else if (a.value.indexOf('{{') >= 0) (function (el, an, tpl) {
          var last; binds.push(function (sc) { var v = fill(tpl, sc); if (v !== last) { el.setAttribute(an, v); last = v; } });
        })(node, a.name, a.value);
      });
      var kids = node.tagName === 'TEMPLATE' ? [] : node.childNodes;
      for (var i = kids.length - 1; i >= 0; i--) walker.push(kids[i]);
    }
  }

  function bindFor(el, binds) {
    var listP = /\{\{\s*([^}]+?)\s*\}\}/.exec(el.getAttribute('list') || '');
    var as = el.getAttribute('as') || 'item';
    var proto = document.createDocumentFragment();
    while (el.firstChild) proto.appendChild(el.firstChild);
    var rows = []; // {nodes, binds}
    binds.push(function (sc) {
      var list = (listP && get(sc, listP[1])) || [];
      while (rows.length > list.length) { var r = rows.pop(); r.nodes.forEach(function (n) { el.removeChild(n); }); }
      while (rows.length < list.length) {
        var f = proto.cloneNode(true), b = [];
        var nodes = Array.prototype.slice.call(f.childNodes);
        nodes.forEach(function (n) { compile(n, b); });
        el.appendChild(f); rows.push({ nodes: nodes, binds: b });
      }
      for (var i = 0; i < list.length; i++) {
        var s2 = Object.create(sc); s2[as] = list[i];
        rows[i].binds.forEach(function (u) { u(s2); });
      }
    });
  }

  function bindIf(el, binds) {
    var vP = /\{\{\s*([^}]+?)\s*\}\}/.exec(el.getAttribute('value') || '');
    var inner = []; var kids = Array.prototype.slice.call(el.childNodes);
    kids.forEach(function (n) { compile(n, inner); });
    var shown;
    binds.push(function (sc) {
      var on = !!(vP && get(sc, vP[1]));
      if (on !== shown) { el.style.display = on ? 'contents' : 'none'; shown = on; }
      if (on) inner.forEach(function (u) { u(sc); });
    });
  }

  function DCLogic(props) { this.props = props || {}; this.state = {}; }
  DCLogic.prototype.setState = function (u) {
    var next = typeof u === 'function' ? u(this.state) : u;
    if (next) { var s = {}; for (var k in this.state) s[k] = this.state[k]; for (var j in next) s[j] = next[j]; this.state = s; }
    if (this.__schedule) this.__schedule();
  };
  DCLogic.prototype.renderVals = function () { return {}; };

  function mount(root, Comp) {
    var binds = []; compile(root, binds);
    var c = new Comp({}); var queued = false;
    function render() { queued = false; var v = c.renderVals() || {}; binds.forEach(function (u) { u(v); }); }
    c.__schedule = function () { if (!queued) { queued = true; requestAnimationFrame(render); } };
    render();
    if (c.componentDidMount) c.componentDidMount();
    return c;
  }

  window.DCLogic = DCLogic;
  window.dcMount = mount;
})();
