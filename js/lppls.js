// LPPLS shape explorer for faster-than-exponential bubbles.
// The sliders change the visible shape; the critical time marker is a fragile
// model parameter, not a claim that real crashes can be timed from the curve.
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
    canvas.className = "lppls-canvas";
    canvas.setAttribute("role", "img");
    canvas.setAttribute("aria-label",
      tr("A faster-than-exponential bubble curve with a marked critical time", "Una curva de burbuja más rápida que exponencial con el tiempo crítico marcado"));
    var ctx = canvas.getContext("2d");
    var controls = document.createElement("div");
    controls.className = "lppls-controls";
    var readout = document.createElement("div");
    readout.className = "lppls-readout";
    var rafId = null;
    var onscreen = true;
    var dirty = true;

    function row(name, min, max, step, value) {
      var label = document.createElement("span");
      label.className = "lppls-label";
      var input = document.createElement("input");
      input.type = "range";
      input.min = min; input.max = max; input.step = step; input.value = value;
      var wrap = document.createElement("label");
      wrap.className = "lppls-row";
      wrap.appendChild(label); wrap.appendChild(input); controls.appendChild(wrap);
      return { name: name, label: label, input: input };
    }

    var growth = row("trend strength", "0.4", "1.8", "0.01", "1.0");
    var feedback = row("feedback exponent", "0.15", "0.85", "0.01", "0.45");
    var wobble = row("log-periodic wobble", "0", "0.28", "0.01", "0.14");
    var critical = row("critical time", "0.75", "1.25", "0.01", "1.00");

    mount.innerHTML = "";
    mount.appendChild(canvas);
    mount.appendChild(readout);
    mount.appendChild(controls);

    function renderFrame() {
      dirty = false;
      var g = parseFloat(growth.input.value);
      var m = parseFloat(feedback.input.value);
      var c = parseFloat(wobble.input.value);
      var tc = parseFloat(critical.input.value);
      growth.label.textContent = tr("trend strength = ", "fuerza de la tendencia = ") + num(g, 2);
      feedback.label.textContent = tr("feedback exponent m = ", "exponente de retroalimentación m = ") + num(m, 2);
      wobble.label.textContent = tr("log-periodic wobble = ", "oscilación log-periódica = ") + num(c, 2);
      critical.label.textContent = tr("model critical time tc = ", "tiempo crítico del modelo tc = ") + num(tc, 2);

      var pts = [];
      var minY = Infinity, maxY = -Infinity;
      for (var i = 0; i <= 240; i++) {
        var t = i / 240 * Math.min(0.98, tc - 0.02);
        var tau = Math.max(0.001, tc - t);
        var base = 1.0 + g * (Math.pow(tc, m) - Math.pow(tau, m));
        var osc = 1 + c * Math.cos(10.5 * Math.log(tau) + 1.2);
        var y = base * osc;
        pts.push({ t: t, y: y });
        if (y < minY) minY = y;
        if (y > maxY) maxY = y;
      }
      function baseAt(t) { var ta = Math.max(0.001, tc - t); return 1 + g * (Math.pow(tc, m) - Math.pow(ta, m)); }
      var bLast = baseAt(pts[pts.length - 1].t);
      var bPrev = baseAt(pts[Math.max(0, pts.length - 8)].t);
      var accel = Math.max(0, (bLast - bPrev) / Math.max(0.001, bPrev));
      readout.textContent = tr("time to model critical point = ", "tiempo hasta el punto crítico del modelo = ") +
        num(Math.max(0, tc - pts[pts.length - 1].t), 2) +
        tr("   local acceleration = ", "   aceleración local = ") + num(accel * 100, 1) + "%";

      ctx.clearRect(0, 0, 560, 300);
      ctx.fillStyle = "#f7f3ec"; ctx.fillRect(0, 0, 560, 300);
      var ox = 54, oy = 248, w = 476, h = 198;
      ctx.strokeStyle = "rgba(112,101,89,.35)";
      ctx.beginPath(); ctx.moveTo(ox, oy); ctx.lineTo(ox + w, oy); ctx.moveTo(ox, oy); ctx.lineTo(ox, oy - h); ctx.stroke();
      var tx = ox + tc / 1.25 * w;
      var windowW = 34;
      ctx.fillStyle = "rgba(175,42,43,.12)";
      ctx.fillRect(Math.max(ox, tx - windowW / 2), oy - h, Math.min(windowW, ox + w - tx + windowW / 2), h);
      ctx.strokeStyle = "rgba(175,42,43,.55)";
      ctx.setLineDash([6, 5]); ctx.beginPath(); ctx.moveTo(tx, oy); ctx.lineTo(tx, oy - h); ctx.stroke(); ctx.setLineDash([]);
      ctx.strokeStyle = "#2b6cb0"; ctx.lineWidth = 2.5; ctx.beginPath();
      for (var j = 0; j < pts.length; j++) {
        var x = ox + pts[j].t / 1.25 * w;
        var ypix = oy - (pts[j].y - minY) / Math.max(0.001, maxY - minY) * h;
        if (j === 0) ctx.moveTo(x, ypix); else ctx.lineTo(x, ypix);
      }
      ctx.stroke();
      ctx.fillStyle = "rgba(51,51,51,.78)";
      ctx.font = "14px serif";
      var hazard = tr("model hazard window", "ventana de riesgo del modelo");
      ctx.fillText(hazard, Math.max(ox + 4, Math.min(tx - 62, ox + w - (ES ? ctx.measureText(hazard).width + 4 : 128))), oy - h + 18);
      ctx.fillText(tr("time", "tiempo"), ox + w - 30, oy + 28);
      ctx.save(); ctx.translate(20, 155); ctx.rotate(-Math.PI / 2); ctx.fillText(tr("price", "precio"), 0, 0); ctx.restore();
    }

    function requestRender() {
      dirty = true;
      if (onscreen && rafId === null) rafId = requestAnimationFrame(loop);
    }

    function loop() {
      if (dirty) renderFrame();
      rafId = null;
    }

    [growth, feedback, wobble, critical].forEach(function (r) {
      r.input.addEventListener("input", requestRender);
    });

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
    var nodes = document.querySelectorAll(".lppls-sim");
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
