// Endogenous-risk feedback loop. A price shock raises measured risk; shared
// rules force sales; sales move the price and make the model read worse.
(function () {
  "use strict";

  function build(mount) {
    if (mount.dataset.mounted) return;
    mount.dataset.mounted = "1";
    var canvas = document.createElement("canvas");
    canvas.width = 560; canvas.height = 300; canvas.className = "risk-feedback-canvas";
    canvas.setAttribute("role", "img");
    canvas.setAttribute("aria-label",
      "A price, measured risk, and forced selling loop over time");
    var ctx = canvas.getContext("2d");
    var controls = document.createElement("div"); controls.className = "risk-feedback-controls";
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
    mount.innerHTML = ""; mount.appendChild(canvas); mount.appendChild(controls);

    function simulate() {
      var lev = parseFloat(leverage.input.value);
      var mono = parseFloat(monoculture.input.value);
      var liq = parseFloat(liquidity.input.value);
      leverage.label.textContent = "leverage / risk-limit pressure = " + lev.toFixed(2);
      monoculture.label.textContent = "shared-rule monoculture = " + mono.toFixed(2);
      liquidity.label.textContent = "market liquidity = " + liq.toFixed(2);
      var p = 1, risk = 0.1, selling = 0, out = [];
      for (var t = 0; t < 80; t++) {
        var shock = t === 10 ? 0.055 : 0;
        risk = 0.86 * risk + 4.2 * Math.max(0, 1 - p);
        selling = Math.max(0, lev * mono * (risk - 0.32));
        p -= shock + selling * (0.018 / liq);
        p += (1 - p) * 0.018;
        p = Math.max(0.35, Math.min(1.04, p));
        out.push({ p: p, risk: risk, selling: selling });
      }
      return out;
    }

    function renderFrame() {
      dirty = false;
      var data = simulate();
      ctx.clearRect(0, 0, 560, 300); ctx.fillStyle = "#f7f3ec"; ctx.fillRect(0, 0, 560, 300);
      var ox = 45, oy = 245, w = 490, h = 200;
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
      plot("risk", "#af2a2b", 0, 1.8);
      plot("selling", "#706559", 0, 1.2);
      ctx.fillStyle = "rgba(51,51,51,.78)"; ctx.font = "13px serif";
      ctx.fillText("blue price · red measured risk · gray forced selling", ox, 22);
      ctx.fillText("time", ox + w - 30, oy + 28);
      ctx.save(); ctx.translate(16, 160); ctx.rotate(-Math.PI / 2); ctx.fillText("level", 0, 0); ctx.restore();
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
    for (var i = 0; i < nodes.length; i++) build(nodes[i]);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
