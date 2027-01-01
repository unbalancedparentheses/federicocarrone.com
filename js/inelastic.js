// Interactive inelastic-markets demand curve: a flow hits an elastic line and a
// steep inelastic line, and the gap is the extra price move. No dependencies.
(function () {
  "use strict";

  var ES = document.documentElement.lang === "es";
  function tr(en, es) { return ES ? es : en; }
  // Argentine number format in Spanish: "1.234,56"; English is untouched.
  function num(x, d) {
    var s = x.toFixed(d);
    if (!ES) return s;
    var p = s.split(".");
    p[0] = p[0].replace(/\B(?=(\d{3})+(?!\d))/g, ".");
    return p.join(",");
  }

  function build(mount) {
    if (mount.dataset.mounted) return;
    mount.dataset.mounted = "1";
    var canvas = document.createElement("canvas");
    canvas.width = 560;
    canvas.height = 300;
    canvas.className = "inelastic-canvas";
    canvas.setAttribute("role", "img");
    canvas.setAttribute("aria-label", tr("Price against net buying flow for an elastic and an inelastic market", "Precio contra flujo neto de compra en un mercado elástico y en uno inelástico"));
    var ctx = canvas.getContext("2d");
    var controls = document.createElement("div");
    controls.className = "inelastic-controls";

    function row(name, min, max, step, value) {
      var r = document.createElement("label");
      r.className = "inelastic-row";
      var span = document.createElement("span");
      span.className = "inelastic-label";
      var input = document.createElement("input");
      input.type = "range";
      input.min = min; input.max = max; input.step = step; input.value = value;
      r.appendChild(span); r.appendChild(input); controls.appendChild(r);
      return { label: span, input: input, name: name };
    }

    var flow = row("flow", "0", "1", "0.01", "0.55");
    var mult = row("inelastic multiplier", "1", "8", "0.1", "5");
    mount.innerHTML = "";
    mount.appendChild(canvas);
    mount.appendChild(controls);

    function render() {
      var f = parseFloat(flow.input.value);
      var m = parseFloat(mult.input.value);
      flow.label.textContent = tr("net buying flow = ", "flujo neto de compra = ") + num(f, 2);
      mult.label.textContent = tr("inelastic multiplier = ", "multiplicador inelástico = ") + num(m, 1) + "x";
      ctx.clearRect(0, 0, 560, 300);
      ctx.fillStyle = "#f7f3ec";
      ctx.fillRect(0, 0, 560, 300);
      var ox = 55, oy = 245, w = 450, h = 205;
      ctx.strokeStyle = "rgba(112,101,89,.35)";
      ctx.beginPath(); ctx.moveTo(ox, oy); ctx.lineTo(ox + w, oy); ctx.moveTo(ox, oy); ctx.lineTo(ox, oy - h); ctx.stroke();
      function line(slope, color, dashed) {
        ctx.save();
        if (dashed) ctx.setLineDash([7, 6]);
        ctx.strokeStyle = color; ctx.lineWidth = 2.5;
        ctx.beginPath();
        ctx.moveTo(ox, oy);
        ctx.lineTo(ox + w, oy - Math.min(h, slope / 8 * h));
        ctx.stroke();
        ctx.restore();
      }
      line(1, "rgba(112,101,89,.85)", true);
      line(m, "#2b6cb0", false);
      var x = ox + f * w;
      var yElastic = oy - f * 1 / 8 * h;
      var yInelastic = oy - f * m / 8 * h;
      ctx.strokeStyle = "rgba(175,42,43,.75)";
      ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(x, oy); ctx.lineTo(x, yInelastic); ctx.stroke();
      ctx.fillStyle = "#af2a2b";
      ctx.beginPath(); ctx.arc(x, yInelastic, 5, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = "#706559";
      ctx.beginPath(); ctx.arc(x, yElastic, 4, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = "rgba(51,51,51,.78)";
      ctx.font = "13px serif";
      ctx.fillText(tr("deep market", "mercado profundo"), ox + 245, oy - 28);
      ctx.fillText(tr("inelastic market", "mercado inelástico"), ox + 235, oy - Math.min(h, m / 8 * h) + 22);
      ctx.fillText(tr("flow", "flujo"), ox + w - 25, oy + 30);
      ctx.save(); ctx.translate(18, 142); ctx.rotate(-Math.PI / 2); ctx.fillText(tr("price move", "movimiento de precio"), 0, 0); ctx.restore();
      ctx.fillText(tr("extra move = ", "movimiento extra = ") + num(Math.max(0, (f * (m - 1))), 2) + tr(" units", " unidades"), ox + 16, 28);
    }

    flow.input.addEventListener("input", render);
    mult.input.addEventListener("input", render);
    render();
  }

  function init() {
    var nodes = document.querySelectorAll(".inelastic-sim");
    // Build each simulation only as it nears the viewport: building every
    // one on load blocked the main thread (750ms on an Explore page).
    if (!("IntersectionObserver" in window)) {
      for (var i = 0; i < nodes.length; i++) build(nodes[i]);
      return;
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        io.unobserve(e.target);
        build(e.target);
      });
    }, { rootMargin: "800px 0px" });
    for (var j = 0; j < nodes.length; j++) io.observe(nodes[j]);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
