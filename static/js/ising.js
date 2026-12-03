// Interactive 2D Ising model on a canvas. No dependencies.
// Each cell is an agent (+1 / -1) that tends to copy its four neighbours.
// Copying strength J pulls neighbors together; temperature T is the strength of
// independent noise; the external field h is "news" that nudges everyone the
// same way. The 2D critical temperature is Tc(J) = 2J / ln(1 + sqrt(2)).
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
      tr("A grid of agents flipping between two colours as temperature changes", "Una grilla de agentes que cambian entre dos colores a medida que cambia la temperatura"));

    var off = document.createElement("canvas");
    off.width = N;
    off.height = N;
    var octx = off.getContext("2d");
    var img = octx.createImageData(N, N);
    var data = img.data;
    var ctx = canvas.getContext("2d");
    ctx.imageSmoothingEnabled = false;

    var attractor = document.createElement("canvas");
    attractor.width = display;
    attractor.height = 140;
    attractor.className = "ising-attractor";
    attractor.setAttribute("role", "img");
    attractor.setAttribute("aria-label",
      tr("A live attractor landscape showing stable moods as valleys", "Un paisaje de atractores en vivo que muestra los estados de ánimo estables como valles"));
    var actx = attractor.getContext("2d");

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
    tSlider.value = "2.0";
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
    playBtn.textContent = tr("Pause", "Pausar");
    var resetBtn = document.createElement("button");
    resetBtn.type = "button";
    resetBtn.textContent = tr("Randomise", "Mezclá");
    var critBtn = document.createElement("button");
    critBtn.type = "button";
    critBtn.textContent = tr("Go to Tc", "Saltá a Tc");
    var readout = document.createElement("span");
    readout.className = "ising-readout";
    bar.appendChild(playBtn);
    bar.appendChild(resetBtn);
    bar.appendChild(critBtn);
    bar.appendChild(readout);
    controls.appendChild(bar);

    mount.innerHTML = "";
    mount.appendChild(canvas);
    mount.appendChild(attractor);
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
      readout.textContent = tr("net mood  m = ", "opinión neta  m = ") + num(mag, 2);
      renderAttractor(mag);
    }

    function landscape(m) {
      var tc = Math.max(0.001, TC_PER_J * J);
      var a = T / tc - 1;
      var field = h / Math.max(0.001, J);
      return 0.5 * a * m * m + 0.25 * m * m * m * m - field * m;
    }

    function renderAttractor(mag) {
      var w = attractor.width, hgt = attractor.height;
      var padX = 28, padTop = 20, padBottom = 28;
      var plotW = w - 2 * padX;
      var plotH = hgt - padTop - padBottom;
      var samples = 180;
      var vals = [];
      var minV = Infinity, maxV = -Infinity;

      for (var i = 0; i <= samples; i++) {
        var m = -1 + 2 * i / samples;
        var v = landscape(m);
        vals.push(v);
        if (v < minV) minV = v;
        if (v > maxV) maxV = v;
      }
      var span = Math.max(0.0001, maxV - minV);

      actx.clearRect(0, 0, w, hgt);
      actx.fillStyle = "rgba(241, 237, 229, 0.7)";
      actx.fillRect(0, 0, w, hgt);

      actx.strokeStyle = "rgba(112, 101, 89, 0.35)";
      actx.lineWidth = 1;
      actx.beginPath();
      actx.moveTo(padX, padTop + plotH);
      actx.lineTo(w - padX, padTop + plotH);
      actx.stroke();

      for (var tick = -1; tick <= 1; tick++) {
        var tx = padX + (tick + 1) * 0.5 * plotW;
        actx.beginPath();
        actx.moveTo(tx, padTop + plotH);
        actx.lineTo(tx, padTop + plotH + 5);
        actx.stroke();
        actx.fillStyle = "rgba(112, 101, 89, 0.85)";
        actx.font = "12px serif";
        actx.textAlign = "center";
        actx.fillText(tick === 0 ? "m = 0" : String(tick), tx, hgt - 7);
      }

      actx.strokeStyle = "rgba(175, 42, 43, 0.9)";
      actx.lineWidth = 2;
      actx.beginPath();
      for (var j = 0; j <= samples; j++) {
        var x = padX + j / samples * plotW;
        var y = padTop + (1 - (vals[j] - minV) / span) * plotH;
        if (j === 0) actx.moveTo(x, y);
        else actx.lineTo(x, y);
      }
      actx.stroke();

      var mx = padX + (clamp(mag, -1, 1) + 1) * 0.5 * plotW;
      var my = padTop + (1 - (landscape(mag) - minV) / span) * plotH;
      actx.fillStyle = mag >= 0 ? "rgb(43, 108, 176)" : "rgb(197, 48, 48)";
      actx.beginPath();
      actx.arc(mx, my, 5, 0, Math.PI * 2);
      actx.fill();
      actx.strokeStyle = "rgba(255,255,255,0.9)";
      actx.lineWidth = 2;
      actx.stroke();

      actx.fillStyle = "rgba(51, 51, 51, 0.78)";
      actx.font = "13px serif";
      actx.textAlign = "left";
      actx.fillText(tr("attractor landscape: valleys are stable moods", "paisaje de atractores: los valles son estados de ánimo estables"), padX, 13);
    }

    function updateLabels() {
      var tc = TC_PER_J * J;
      var beta = 1 / T;
      var betaJ = J / T;
      var near = Math.abs(T - tc) < 0.06 ? tr("  (the critical edge)", "  (el borde crítico)") : "";
      tWrap.label.textContent = tr("temperature  T = ", "temperatura  T = ") + num(T, 2) +
        "   (β = " + num(beta, 2) + ", Tc(J) ≈ " + num(tc, 2) + ")" + near;
      jWrap.label.textContent = tr("copying  J = ", "imitación  J = ") + num(J, 2) +
        "   (J/T = " + num(betaJ, 2) + ")";
      hWrap.label.textContent = tr("news  h = ", "noticias  h = ") + num(h, 2);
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
      playBtn.textContent = running ? tr("Pause", "Pausar") : tr("Run", "Correr");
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
      playBtn.textContent = tr("Run", "Correr");
    }

    // Burn in a few sweeps so the opening frame already shows domains, not
    // random static (this also gives the paused / reduced-motion case a
    // structured first frame).
    step(40);
    render();
    sync();
  }

  function init() {
    var nodes = document.querySelectorAll(".ising-sim");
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

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
