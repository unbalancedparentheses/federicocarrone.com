// Endogenous-risk feedback loop. A price shock raises measured risk; shared
// rules force sales; sales move the price and make the model read worse.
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
    canvas.width = 560; canvas.height = 300; canvas.className = "risk-feedback-canvas";
    canvas.setAttribute("role", "img");
    canvas.setAttribute("aria-label",
      tr("A price, measured risk, and forced selling loop over time", "Un circuito de precio, riesgo medido y ventas forzadas a lo largo del tiempo"));
    var ctx = canvas.getContext("2d");
    var controls = document.createElement("div"); controls.className = "risk-feedback-controls";
    var readout = document.createElement("div");
    readout.className = "risk-feedback-readout";
    var rafId = null;
    var onscreen = true;
    var dirty = true;
    function row(name, min, max, step, value) {
      var w = document.createElement("label"); w.className = "risk-feedback-row";
      var l = document.createElement("span"); l.className = "risk-feedback-label";
      var i = document.createElement("input"); i.type = "range"; i.min = min; i.max = max; i.step = step; i.value = value;
      w.appendChild(l); w.appendChild(i); controls.appendChild(w); return { name: name, label: l, input: i };
    }
    var leverage = row("leverage", "0", "1", "0.01", "0.65");
    var monoculture = row("monoculture", "0", "1", "0.01", "0.80");
    var liquidity = row("liquidity", "0.2", "1.5", "0.01", "0.60");
    mount.innerHTML = ""; mount.appendChild(canvas); mount.appendChild(readout); mount.appendChild(controls);

    function simulate() {
      var lev = parseFloat(leverage.input.value);
      var mono = parseFloat(monoculture.input.value);
      var liq = parseFloat(liquidity.input.value);
      leverage.label.textContent = tr("leverage / risk-limit pressure = ", "apalancamiento / presión de los límites de riesgo = ") + num(lev, 2);
      monoculture.label.textContent = tr("shared-rule monoculture = ", "monocultivo de una regla compartida = ") + num(mono, 2);
      liquidity.label.textContent = tr("market liquidity = ", "liquidez del mercado = ") + num(liq, 2);
      var p = 1, risk = 0.1, selling = 0, out = [];
      for (var t = 0; t < 80; t++) {
        var shock = t === 10 ? 0.055 : 0;
        risk = Math.min(3.5, 0.86 * risk + 4.2 * Math.max(0, 1 - p));
        selling = Math.min(2, Math.max(0, lev * mono * (risk - 0.32)));
        p -= shock + selling * (0.018 / liq);
        p += (1 - p) * 0.018;
        p = Math.max(0.35, Math.min(1.04, p));
        out.push({ p: p, risk: risk, selling: selling, shock: shock });
      }
      return out;
    }

    function renderFrame() {
      dirty = false;
      var data = simulate();
      var trough = 1, maxRisk = 0, maxSelling = 0;
      for (var s = 0; s < data.length; s++) {
        if (data[s].p < trough) trough = data[s].p;
        if (data[s].risk > maxRisk) maxRisk = data[s].risk;
        if (data[s].selling > maxSelling) maxSelling = data[s].selling;
      }
      readout.textContent = tr("max drawdown = ", "caída máxima = ") + num(Math.max(0, 1 - trough) * 100, 1) +
        tr("%   max measured risk = ", "%   riesgo medido máximo = ") + num(maxRisk, 2) +
        tr("   max forced selling = ", "   ventas forzadas máximas = ") + num(maxSelling, 2);
      ctx.clearRect(0, 0, 560, 300); ctx.fillStyle = "#f7f3ec"; ctx.fillRect(0, 0, 560, 300);
      var ox = 54, oy = 246, w = 484, h = 196;
      ctx.strokeStyle = "rgba(112,101,89,.35)"; ctx.beginPath(); ctx.moveTo(ox, oy); ctx.lineTo(ox + w, oy); ctx.moveTo(ox, oy); ctx.lineTo(ox, oy - h); ctx.stroke();
      function plot(field, color, min, max) {
        ctx.strokeStyle = color; ctx.lineWidth = 2.3; ctx.beginPath();
        for (var i = 0; i < data.length; i++) {
          var x = ox + i / (data.length - 1) * w;
          var y = oy - (data[i][field] - min) / (max - min) * h;
          if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
        }
        ctx.stroke();
      }
      plot("p", "#2b6cb0", 0.35, 1.04);
      plot("risk", "#af2a2b", 0, 3.5);
      plot("selling", "#706559", 0, 2);
      var shockX = ox + 10 / (data.length - 1) * w;
      ctx.strokeStyle = "rgba(51,51,51,.45)";
      ctx.setLineDash([5, 4]);
      ctx.lineWidth = 1.4;
      ctx.beginPath(); ctx.moveTo(shockX, oy); ctx.lineTo(shockX, oy - h); ctx.stroke();
      ctx.setLineDash([]);
      ctx.fillStyle = "rgba(51,51,51,.78)"; ctx.font = "14px serif";
      var lgPrice = tr("price", "precio"), lgRisk = tr("risk", "riesgo");
      var xRisk = ES ? ox + ctx.measureText(lgPrice).width + 12 : ox + 48;
      var xSell = ES ? xRisk + ctx.measureText(lgRisk).width + 12 : ox + 84;
      ctx.fillStyle = "#2b6cb0"; ctx.fillText(lgPrice, ox, 22);
      ctx.fillStyle = "#af2a2b"; ctx.fillText(lgRisk, xRisk, 22);
      ctx.fillStyle = "#706559"; ctx.fillText(tr("selling", "ventas"), xSell, 22);
      ctx.fillStyle = "rgba(51,51,51,.78)";
      ctx.fillText(tr("initial shock", "shock inicial"), shockX + 6, oy - h + 18);
      ctx.fillText(tr("time", "tiempo"), ox + w - 30, oy + 28);
      ctx.save(); ctx.translate(21, 160); ctx.rotate(-Math.PI / 2); ctx.fillText(tr("normalized level", "nivel normalizado"), 0, 0); ctx.restore();
    }
    function requestRender() {
      dirty = true;
      if (onscreen && rafId === null) rafId = requestAnimationFrame(loop);
    }
    function loop() {
      if (dirty) renderFrame();
      rafId = null;
    }
    [leverage, monoculture, liquidity].forEach(function (r) { r.input.addEventListener("input", requestRender); });
    if ("IntersectionObserver" in window) {
      var io = new IntersectionObserver(function (entries) {
        onscreen = entries[0].isIntersecting;
        if (onscreen) requestRender();
      }, { threshold: 0 });
      io.observe(mount);
    }
    renderFrame();
  }
  function init() {
    var nodes = document.querySelectorAll(".risk-feedback-sim");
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
