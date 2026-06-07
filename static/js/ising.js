// Interactive 2D Ising model on a canvas. No dependencies.
// Each cell is an agent (+1 / -1) that tends to copy its four neighbours.
// Copying strength J pulls neighbors together; temperature T is the strength of
// independent noise; the external field h is "news" that nudges everyone the
// same way. The 2D critical temperature is Tc(J) = 2J / ln(1 + sqrt(2)).
(function () {
  "use strict";

  var TC_PER_J = 2 / Math.log(1 + Math.SQRT2);

  function clamp(v, lo, hi) { return v < lo ? lo : v > hi ? hi : v; }

  function build(mount) {
    if (mount.dataset.mounted) return;
    mount.dataset.mounted = "1";

    var N = parseInt(mount.dataset.n || "220", 10);
    var display = parseInt(mount.dataset.display || "440", 10);

    // --- DOM ---------------------------------------------------------------
    var canvas = document.createElement("canvas");
    canvas.width = display;
    canvas.height = display;
    canvas.className = "ising-canvas";
    canvas.setAttribute("role", "img");
    canvas.setAttribute("aria-label",
      "A grid of agents flipping between two colours as temperature changes");

    var off = document.createElement("canvas");
    off.width = N;
    off.height = N;
    var octx = off.getContext("2d");
    var img = octx.createImageData(N, N);
    var data = img.data;
    var ctx = canvas.getContext("2d");
    ctx.imageSmoothingEnabled = false;

    var controls = document.createElement("div");
    controls.className = "ising-controls";

    function row(labelText) {
      var r = document.createElement("label");
      r.className = "ising-row";
      var span = document.createElement("span");
      span.className = "ising-label";
      span.textContent = labelText;
      r.appendChild(span);
      return { row: r, label: span };
    }

    // temperature
    var tWrap = row("");
    var tSlider = document.createElement("input");
    tSlider.type = "range";
    tSlider.min = "0.6";
    tSlider.max = "4.5";
    tSlider.step = "0.01";
    tSlider.value = "2.27";
    tWrap.row.appendChild(tSlider);
    controls.appendChild(tWrap.row);

    // copying strength
    var jWrap = row("");
    var jSlider = document.createElement("input");
    jSlider.type = "range";
    jSlider.min = "0.2";
    jSlider.max = "1.8";
    jSlider.step = "0.01";
    jSlider.value = "1";
    jWrap.row.appendChild(jSlider);
    controls.appendChild(jWrap.row);

    // field
    var hWrap = row("");
    var hSlider = document.createElement("input");
    hSlider.type = "range";
    hSlider.min = "-0.6";
    hSlider.max = "0.6";
    hSlider.step = "0.01";
    hSlider.value = "0";
    hWrap.row.appendChild(hSlider);
    controls.appendChild(hWrap.row);

    // buttons + readout
    var bar = document.createElement("div");
    bar.className = "ising-bar";
    var playBtn = document.createElement("button");
    playBtn.type = "button";
    playBtn.textContent = "Pause";
    var resetBtn = document.createElement("button");
    resetBtn.type = "button";
    resetBtn.textContent = "Randomise";
    var critBtn = document.createElement("button");
    critBtn.type = "button";
    critBtn.textContent = "Go to Tc";
    var readout = document.createElement("span");
    readout.className = "ising-readout";
    bar.appendChild(playBtn);
    bar.appendChild(resetBtn);
    bar.appendChild(critBtn);
    bar.appendChild(readout);
    controls.appendChild(bar);

    mount.innerHTML = "";
    mount.appendChild(canvas);
    mount.appendChild(controls);

    // --- model -------------------------------------------------------------
    var spins = new Int8Array(N * N);
    function randomize() {
      for (var i = 0; i < spins.length; i++) spins[i] = Math.random() < 0.5 ? 1 : -1;
    }
    randomize();

    var T = parseFloat(tSlider.value);
    var J = parseFloat(jSlider.value);
    var h = parseFloat(hSlider.value);
    var running = true;

    // Boltzmann lookup: prob[spIndex][sumIndex], sum in {-4,-2,0,2,4}.
    // dE = 2*s*(J*neighbourSum + h) -> flip accepted if dE<=0 or rand<exp(-dE/T)
    var prob = [new Float64Array(5), new Float64Array(5)];
    function rebuildTable() {
      var sums = [-4, -2, 0, 2, 4];
      for (var si = 0; si < 2; si++) {
        var s = si === 0 ? 1 : -1;
        for (var k = 0; k < 5; k++) {
          var dE = 2 * s * (J * sums[k] + h);
          prob[si][k] = dE <= 0 ? 1 : Math.exp(-dE / T);
        }
      }
    }
    rebuildTable();

    function step(sweeps) {
      var n = N, len = n * n;
      for (var sw = 0; sw < sweeps; sw++) {
        for (var c = 0; c < len; c++) {
          var x = (Math.random() * n) | 0;
          var y = (Math.random() * n) | 0;
          var i = y * n + x;
          var sp = spins[i];
          var up = spins[((y - 1 + n) % n) * n + x];
          var dn = spins[((y + 1) % n) * n + x];
          var lf = spins[y * n + ((x - 1 + n) % n)];
          var rt = spins[y * n + ((x + 1) % n)];
          var sumIdx = (up + dn + lf + rt + 4) >> 1;
          var p = prob[sp === 1 ? 0 : 1][sumIdx];
          if (p >= 1 || Math.random() < p) spins[i] = -sp;
        }
      }
    }

    function render() {
      var m = 0;
      for (var i = 0; i < spins.length; i++) {
        var o = i << 2;
        if (spins[i] === 1) { data[o] = 43; data[o + 1] = 108; data[o + 2] = 176; m++; }
        else { data[o] = 197; data[o + 1] = 48; data[o + 2] = 48; }
        data[o + 3] = 255;
      }
      octx.putImageData(img, 0, 0);
      ctx.drawImage(off, 0, 0, N, N, 0, 0, display, display);
      var mag = (2 * m - spins.length) / spins.length;
      readout.textContent = "net opinion m = " + mag.toFixed(2);
    }

    function updateLabels() {
      var tc = TC_PER_J * J;
      var beta = 1 / T;
      var betaJ = J / T;
      var near = Math.abs(T - tc) < 0.06 ? "  (the critical edge)" : "";
      tWrap.label.textContent = "temperature  T = " + T.toFixed(2) +
        "   (β = " + beta.toFixed(2) + ", Tc(J) ≈ " + tc.toFixed(2) + ")" + near;
      jWrap.label.textContent = "copying  J = " + J.toFixed(2) +
        "   (J/T = " + betaJ.toFixed(2) + ")";
      hWrap.label.textContent = "news  h = " + h.toFixed(2);
    }
    updateLabels();

    // --- events ------------------------------------------------------------
    tSlider.addEventListener("input", function () {
      T = clamp(parseFloat(tSlider.value), 0.05, 10);
      rebuildTable();
      updateLabels();
    });
    jSlider.addEventListener("input", function () {
      J = clamp(parseFloat(jSlider.value), 0.01, 5);
      rebuildTable();
      updateLabels();
    });
    hSlider.addEventListener("input", function () {
      h = parseFloat(hSlider.value);
      rebuildTable();
      updateLabels();
    });
    // --- loop --------------------------------------------------------------
    var rafId = null;
    var onscreen = true;

    function loop() {
      if (running) step(2);
      render();
      rafId = requestAnimationFrame(loop);
    }

    // Run only when the simulation is both playing and on screen. Off-screen we
    // cancel the frame loop entirely so a long essay does not keep a Monte Carlo
    // running in the background.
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

    playBtn.addEventListener("click", function () {
      running = !running;
      playBtn.textContent = running ? "Pause" : "Run";
      sync();
    });
    resetBtn.addEventListener("click", function () {
      randomize();
      if (rafId === null) render();
    });
    critBtn.addEventListener("click", function () {
      var tc = TC_PER_J * J;
      tSlider.value = tc.toFixed(2);
      T = tc;
      rebuildTable();
      updateLabels();
    });

    if ("IntersectionObserver" in window) {
      var io = new IntersectionObserver(function (entries) {
        onscreen = entries[0].isIntersecting;
        sync();
      }, { threshold: 0 });
      io.observe(mount);
    }

    // Start paused for readers who prefer reduced motion.
    if (window.matchMedia &&
        window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
      running = false;
      playBtn.textContent = "Run";
    }

    render();
    sync();
  }

  function init() {
    var nodes = document.querySelectorAll(".ising-sim");
    for (var i = 0; i < nodes.length; i++) build(nodes[i]);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
