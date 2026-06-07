// Hill tail-index estimator explorer. One sample can produce very different
// tail estimates as the threshold moves deeper into the tail.
(function () {
  "use strict";

  function pareto(alpha) {
    return Math.pow(1 - Math.random(), -1 / alpha);
  }

  function build(mount) {
    if (mount.dataset.mounted) return;
    mount.dataset.mounted = "1";

    var canvas = document.createElement("canvas");
    canvas.width = 560; canvas.height = 310; canvas.className = "tail-estimator-canvas";
    var ctx = canvas.getContext("2d");
    var controls = document.createElement("div");
    controls.className = "tail-estimator-controls";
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
    resample.textContent = "Resample";
    bar.appendChild(resample);
    controls.appendChild(bar);
    mount.innerHTML = ""; mount.appendChild(canvas); mount.appendChild(controls);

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

    function render() {
      var k = parseInt(threshold.value, 10);
      var alpha = hill(k);
      label.textContent = "tail threshold: top k = " + k +
        " observations   Hill alpha = " + alpha.toFixed(2);

      ctx.clearRect(0, 0, 560, 310);
      ctx.fillStyle = "#f7f3ec"; ctx.fillRect(0, 0, 560, 310);
      var ox = 48, oy = 252, w = 475, h = 205;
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
      var minA = 0.8, maxA = 3.4;
      ctx.strokeStyle = "rgba(51,51,51,.75)"; ctx.lineWidth = 2; ctx.beginPath();
      for (var j = 0; j < estimates.length; j++) {
        var ex = ox + (estimates[j].k - 20) / 340 * w;
        var ey = 55 - (estimates[j].a - minA) / (maxA - minA) * 45;
        if (j === 0) ctx.moveTo(ex, ey); else ctx.lineTo(ex, ey);
      }
      ctx.stroke();
      var ty = 55 - (1.7 - minA) / (maxA - minA) * 45;
      ctx.strokeStyle = "rgba(47,133,90,.85)"; ctx.setLineDash([5, 4]); ctx.lineWidth = 1.5;
      ctx.beginPath(); ctx.moveTo(ox, ty); ctx.lineTo(ox + w, ty); ctx.stroke(); ctx.setLineDash([]);
      ctx.fillStyle = "rgba(47,133,90,.95)"; ctx.font = "11px serif";
      ctx.fillText("true α = 1.7", ox + w - 80, ty - 5);
      var cx = ox + (k - 20) / 340 * w;
      var cy = 55 - (alpha - minA) / (maxA - minA) * 45;
      ctx.fillStyle = "#af2a2b"; ctx.beginPath(); ctx.arc(cx, cy, 4, 0, Math.PI * 2); ctx.fill();

      ctx.fillStyle = "rgba(51,51,51,.78)"; ctx.font = "13px serif";
      ctx.fillText("rank-size plot: red points are the fitted tail", ox, 22);
      ctx.fillText("Hill estimate as threshold moves", ox, 82);
      ctx.fillText("rank", ox + w - 25, oy + 28);
      ctx.save(); ctx.translate(17, 160); ctx.rotate(-Math.PI / 2); ctx.fillText("loss size", 0, 0); ctx.restore();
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
    for (var i = 0; i < nodes.length; i++) build(nodes[i]);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
