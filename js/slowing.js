// Interactive critical-slowing-down toy: an AR(1) process whose valley flattens
// as rho approaches 1, so variance and autocorrelation both rise. No dependencies.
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
    canvas.height = 260;
    canvas.className = "slowing-canvas";
    canvas.setAttribute("role", "img");
    canvas.setAttribute("aria-label", tr("A wandering time series with a flattening valley and variance and autocorrelation bars", "Una serie temporal que deambula, con un valle que se aplana y barras de varianza y autocorrelación"));
    var ctx = canvas.getContext("2d");
    var controls = document.createElement("div");
    controls.className = "slowing-controls";
    var readout = document.createElement("div");
    readout.className = "slowing-readout";
    var row = document.createElement("label");
    row.className = "slowing-row";
    var label = document.createElement("span");
    label.className = "slowing-label";
    var slider = document.createElement("input");
    slider.type = "range";
    slider.min = "0.15";
    slider.max = "0.98";
    slider.step = "0.01";
    slider.value = "0.88";
    row.appendChild(label);
    row.appendChild(slider);
    controls.appendChild(row);
    mount.innerHTML = "";
    mount.appendChild(canvas);
    mount.appendChild(readout);
    mount.appendChild(controls);
    var xs = [];
    var xState = 0;
    var running = true;
    var onscreen = true;
    var rafId = null;

    function seed(rho) {
      xs = [];
      xState = 0;
      for (var i = 0; i < 180; i++) step(rho);
    }

    function step(rho) {
      var sigma = 0.16;
      xState = rho * xState + sigma * (Math.random() * 2 - 1);
      xs.push(xState);
      if (xs.length > 180) xs.shift();
    }

    function stats(xs) {
      var n = xs.length, mean = 0;
      for (var i = 0; i < n; i++) mean += xs[i];
      mean /= n;
      var v = 0, cov = 0;
      for (var j = 0; j < n; j++) v += Math.pow(xs[j] - mean, 2);
      for (var k = 1; k < n; k++) cov += (xs[k] - mean) * (xs[k - 1] - mean);
      v /= n;
      cov /= n - 1;
      return { variance: v, ac: v > 0 ? cov / v : 0 };
    }

    function render() {
      var rho = parseFloat(slider.value);
      var st = stats(xs);
      label.textContent = tr("valley flatness / recovery memory  ρ = ", "planitud del valle / memoria de recuperación  ρ = ") + num(rho, 2) +
        tr("   variance = ", "   varianza = ") + num(st.variance, 3);
      readout.textContent = tr("autocorrelation = ", "autocorrelación = ") + num(st.ac, 2) +
        tr("   recovery speed = ", "   velocidad de recuperación = ") + num(1 - rho, 2);

      ctx.clearRect(0, 0, 560, 260);
      ctx.fillStyle = "#f7f3ec";
      ctx.fillRect(0, 0, 560, 260);

      ctx.strokeStyle = "rgba(112,101,89,.35)";
      ctx.beginPath();
      ctx.moveTo(30, 130);
      ctx.lineTo(530, 130);
      ctx.stroke();

      ctx.strokeStyle = "#2b6cb0";
      ctx.lineWidth = 2;
      ctx.beginPath();
      for (var i = 0; i < xs.length; i++) {
        var x = 30 + i / (xs.length - 1) * 500;
        var y = Math.max(8, Math.min(252, 130 - xs[i] * 80));
        if (i === 0) ctx.moveTo(x, y);
        else ctx.lineTo(x, y);
      }
      ctx.stroke();

      var cx = 90, base = 232, depth = 65 * (1 - rho) + 7;
      ctx.strokeStyle = "#af2a2b";
      ctx.lineWidth = 2;
      ctx.beginPath();
      for (var j = -75; j <= 75; j++) {
        var px = cx + j;
        var py = base - depth + depth * Math.pow(j / 75, 2);
        if (j === -75) ctx.moveTo(px, py);
        else ctx.lineTo(px, py);
      }
      ctx.stroke();
      ctx.fillStyle = "#333";
      ctx.beginPath();
      ctx.arc(cx, base - depth + 4, 5, 0, Math.PI * 2);
      ctx.fill();

      function bar(x, value, max, color, text) {
        ctx.fillStyle = "rgba(112,101,89,.22)";
        ctx.fillRect(x, 205, 60, -100);
        ctx.fillStyle = color;
        ctx.fillRect(x, 205, 60, -Math.max(4, Math.min(100, value / max * 100)));
        ctx.fillStyle = "rgba(51,51,51,.78)";
        ctx.font = "12px serif";
        ctx.textAlign = "center";
        ctx.fillText(text, x + 30, 224);
      }
      bar(365, st.variance, 0.08, "#2b6cb0", tr("variance", "varianza"));
      bar(445, Math.max(0, st.ac), 1, "#af2a2b", tr("autocorr", "autocorr."));
      ctx.textAlign = "left";
    }

    function loop() {
      var rho = parseFloat(slider.value);
      step(rho);
      render();
      rafId = requestAnimationFrame(loop);
    }

    function sync() {
      var active = running && onscreen;
      if (active && rafId === null) {
        rafId = requestAnimationFrame(loop);
      } else if (!active && rafId !== null) {
        cancelAnimationFrame(rafId);
        rafId = null;
        render();
      }
    }

    slider.addEventListener("input", function () {
      seed(parseFloat(slider.value));
      render();
    });

    if ("IntersectionObserver" in window) {
      var io = new IntersectionObserver(function (entries) {
        onscreen = entries[0].isIntersecting;
        sync();
      }, { threshold: 0 });
      io.observe(mount);
    }

    if (window.matchMedia &&
        window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
      running = false;
    }
    seed(parseFloat(slider.value));
    render();
    sync();
  }

  function init() {
    var nodes = document.querySelectorAll(".slowing-sim");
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
