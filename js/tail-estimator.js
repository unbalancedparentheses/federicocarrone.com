// Hill tail-index estimator explorer. One sample can produce very different
// tail estimates as the threshold moves deeper into the tail.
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

  function pareto(alpha) {
    return Math.pow(1 - Math.random(), -1 / alpha);
  }

  function build(mount) {
    if (mount.dataset.mounted) return;
    mount.dataset.mounted = "1";

    var canvas = document.createElement("canvas");
    canvas.width = 560; canvas.height = 350; canvas.className = "tail-estimator-canvas";
    canvas.setAttribute("role", "img");
    canvas.setAttribute("aria-label", tr("A rank-size loss plot and a Hill tail-index estimate across thresholds", "Un gráfico rango-tamaño de pérdidas y la estimación de Hill del índice de cola para distintos umbrales"));
    var ctx = canvas.getContext("2d");
    var controls = document.createElement("div");
    controls.className = "tail-estimator-controls";
    var readout = document.createElement("div");
    readout.className = "tail-estimator-readout";
    var wrap = document.createElement("label");
    wrap.className = "tail-estimator-row";
    var label = document.createElement("span");
    label.className = "tail-estimator-label";
    var threshold = document.createElement("input");
    threshold.type = "range"; threshold.min = "20"; threshold.max = "360"; threshold.step = "1"; threshold.value = "90";
    wrap.appendChild(label); wrap.appendChild(threshold); controls.appendChild(wrap);
    var bar = document.createElement("div");
    bar.className = "tail-estimator-bar";
    var resample = document.createElement("button");
    resample.type = "button";
    resample.textContent = tr("Resample", "Nueva muestra");
    bar.appendChild(resample);
    controls.appendChild(bar);
    mount.innerHTML = ""; mount.appendChild(canvas); mount.appendChild(readout); mount.appendChild(controls);

    var sample = [];
    function resampleData() {
      sample = [];
      for (var i = 0; i < 500; i++) sample.push(pareto(1.7));
      sample.sort(function (a, b) { return b - a; });
    }
    resampleData();

    function hill(k) {
      var xk = sample[k];
      var sum = 0;
      for (var i = 0; i < k; i++) sum += Math.log(sample[i] / xk);
      return k / Math.max(0.0001, sum);
    }

    function regime(alpha) {
      if (alpha <= 1) return tr("infinite mean", "media infinita");
      if (alpha <= 2) return tr("finite mean, infinite variance", "media finita, varianza infinita");
      return tr("finite variance", "varianza finita");
    }

    function render() {
      var k = parseInt(threshold.value, 10);
      var alpha = hill(k);
      label.textContent = tr("tail threshold: top k = ", "umbral de cola: las k = ") + k +
        tr(" observations   Hill alpha = ", " observaciones más grandes   alpha de Hill = ") + num(alpha, 2);
      readout.textContent = "alpha = " + num(alpha, 2) +
        tr("   regime: ", "   régimen: ") + regime(alpha) +
        tr("   points used = ", "   puntos usados = ") + k + tr(" of ", " de ") + sample.length;

      ctx.clearRect(0, 0, 560, 350);
      ctx.fillStyle = "#f7f3ec"; ctx.fillRect(0, 0, 560, 350);
      var ox = 54, oy = 292, w = 475, h = 194;
      ctx.strokeStyle = "rgba(112,101,89,.35)";
      ctx.beginPath(); ctx.moveTo(ox, oy); ctx.lineTo(ox + w, oy); ctx.moveTo(ox, oy); ctx.lineTo(ox, oy - h); ctx.stroke();

      var maxRank = sample.length;
      var maxVal = Math.log10(sample[0]);
      var minVal = Math.log10(sample[sample.length - 1]);
      for (var i = 0; i < sample.length; i++) {
        var x = ox + Math.log10(i + 1) / Math.log10(maxRank) * w;
        var y = oy - (Math.log10(sample[i]) - minVal) / (maxVal - minVal) * h;
        ctx.fillStyle = i < k ? "rgba(175,42,43,.8)" : "rgba(43,108,176,.35)";
        ctx.beginPath(); ctx.arc(x, y, i < k ? 2.3 : 1.6, 0, Math.PI * 2); ctx.fill();
      }

      var estimates = [];
      for (var kk = 20; kk <= 360; kk += 4) estimates.push({ k: kk, a: hill(kk) });
      var minA = 0.5, maxA = 3.4;
      function alphaY(a) { return 94 - (a - minA) / (maxA - minA) * 76; }
      function band(aTop, aBottom, text, fill) {
        var yTop = alphaY(aTop);
        var yBottom = alphaY(aBottom);
        ctx.fillStyle = fill;
        ctx.fillRect(ox, yTop, w, yBottom - yTop);
        ctx.fillStyle = "rgba(51,51,51,.62)";
        ctx.font = "12px serif";
        ctx.fillText(text, ox + 4, yTop + 13);
      }
      band(maxA, 2, tr("finite variance", "varianza finita"), "rgba(43,108,176,.08)");
      band(2, 1, tr("infinite variance", "varianza infinita"), "rgba(213,196,158,.16)");
      band(1, minA, tr("infinite mean", "media infinita"), "rgba(175,42,43,.08)");
      function refLine(a, text, color) {
        var yy = alphaY(a);
        ctx.strokeStyle = color;
        ctx.setLineDash([4, 4]);
        ctx.lineWidth = 1.3;
        ctx.beginPath(); ctx.moveTo(ox, yy); ctx.lineTo(ox + w, yy); ctx.stroke();
        ctx.setLineDash([]);
        ctx.fillStyle = color;
        ctx.font = "12px serif";
        ctx.fillText(text, ox + w - 158, yy - 4);
      }
      refLine(2, tr("alpha = 2: variance line", "alpha = 2: línea de varianza"), "rgba(43,108,176,.82)");
      refLine(1, tr("alpha = 1: mean line", "alpha = 1: línea de la media"), "rgba(175,42,43,.78)");
      ctx.strokeStyle = "rgba(51,51,51,.75)"; ctx.lineWidth = 2; ctx.beginPath();
      for (var j = 0; j < estimates.length; j++) {
        var ex = ox + (estimates[j].k - 20) / 340 * w;
        var ey = alphaY(estimates[j].a);
        if (j === 0) ctx.moveTo(ex, ey); else ctx.lineTo(ex, ey);
      }
      ctx.stroke();
      var ty = alphaY(1.7);
      ctx.strokeStyle = "rgba(47,133,90,.85)"; ctx.setLineDash([5, 4]); ctx.lineWidth = 1.5;
      ctx.beginPath(); ctx.moveTo(ox, ty); ctx.lineTo(ox + w, ty); ctx.stroke(); ctx.setLineDash([]);
      ctx.fillStyle = "rgba(47,133,90,.95)"; ctx.font = "12px serif";
      ctx.fillText(tr("true α = 1.7", "α real = 1,7"), ox + w - 80, ty - 5);
      var cx = ox + (k - 20) / 340 * w;
      var cy = alphaY(alpha);
      ctx.fillStyle = "#af2a2b"; ctx.beginPath(); ctx.arc(cx, cy, 4, 0, Math.PI * 2); ctx.fill();

      ctx.fillStyle = "rgba(51,51,51,.78)"; ctx.font = "14px serif";
      ctx.fillText(tr("rank", "rango"), ox + w - 25, oy + 28);
      ctx.fillText(tr("Hill alpha", "alpha de Hill"), ox, 110);
      ctx.save(); ctx.translate(21, 180); ctx.rotate(-Math.PI / 2); ctx.fillText(tr("loss size", "tamaño de la pérdida"), 0, 0); ctx.restore();
    }

    threshold.addEventListener("input", render);
    resample.addEventListener("click", function () {
      resampleData();
      render();
    });
    render();
  }

  function init() {
    var nodes = document.querySelectorAll(".tail-estimator-sim");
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
