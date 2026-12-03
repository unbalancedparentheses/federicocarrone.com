// Interactive Abelian sandpile. No dependencies.
// A grain is added, cells with height >= 4 topple into their four neighbours,
// and grains that leave the boundary dissipate. The result is a driven,
// dissipative system that self-organizes near a critical slope.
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

  function clamp(v, lo, hi) { return v < lo ? lo : v > hi ? hi : v; }

  function build(mount) {
    if (mount.dataset.mounted) return;
    mount.dataset.mounted = "1";

    var N = parseInt(mount.dataset.n || "96", 10);
    var display = parseInt(mount.dataset.display || "384", 10);
    var histW = 170, histH = display;

    var stage = document.createElement("div");
    stage.className = "sandpile-stage";

    var canvas = document.createElement("canvas");
    canvas.width = display;
    canvas.height = display;
    canvas.className = "sandpile-canvas";
    canvas.setAttribute("role", "img");
    canvas.setAttribute("aria-label", tr("A sandpile grid with cells colored by grain height", "Una grilla de pila de arena con las celdas coloreadas según la altura de granos"));

    var hist = document.createElement("canvas");
    hist.width = histW;
    hist.height = histH;
    hist.className = "sandpile-hist";
    hist.setAttribute("role", "img");
    hist.setAttribute("aria-label", tr("A log-log histogram of avalanche sizes", "Un histograma log-log de los tamaños de avalancha"));

    stage.appendChild(canvas);
    stage.appendChild(hist);

    var controls = document.createElement("div");
    controls.className = "sandpile-controls";

    function row() {
      var r = document.createElement("label");
      r.className = "sandpile-row";
      var span = document.createElement("span");
      span.className = "sandpile-label";
      r.appendChild(span);
      return { row: r, label: span };
    }

    var speedWrap = row();
    var speed = document.createElement("input");
    speed.type = "range";
    speed.min = "1";
    speed.max = "80";
    speed.step = "1";
    speed.value = "6";
    speedWrap.row.appendChild(speed);
    controls.appendChild(speedWrap.row);

    var bar = document.createElement("div");
    bar.className = "sandpile-bar";
    var playBtn = document.createElement("button");
    playBtn.type = "button";
    playBtn.textContent = tr("Pause", "Pausar");
    var stepBtn = document.createElement("button");
    stepBtn.type = "button";
    stepBtn.textContent = tr("Drop one", "Tirá un grano");
    var resetBtn = document.createElement("button");
    resetBtn.type = "button";
    resetBtn.textContent = tr("Reset", "Reiniciá");
    var readout = document.createElement("span");
    readout.className = "sandpile-readout";
    bar.appendChild(playBtn);
    bar.appendChild(stepBtn);
    bar.appendChild(resetBtn);
    bar.appendChild(readout);
    controls.appendChild(bar);

    mount.innerHTML = "";
    mount.appendChild(stage);
    mount.appendChild(controls);

    var heights = new Uint8Array(N * N);
    var marks = new Uint8Array(N * N);
    var avalancheCounts = Object.create(null);
    var totalDrops = 0;
    var lastAvalanche = 0;
    var maxAvalanche = 0;
    var running = true;
    var onscreen = true;
    var rafId = null;

    var off = document.createElement("canvas");
    off.width = N;
    off.height = N;
    var octx = off.getContext("2d");
    var img = octx.createImageData(N, N);
    var pixels = img.data;
    var ctx = canvas.getContext("2d");
    ctx.imageSmoothingEnabled = false;
    var hctx = hist.getContext("2d");

    function reset() {
      heights.fill(0);
      marks.fill(0);
      avalancheCounts = Object.create(null);
      totalDrops = 0;
      lastAvalanche = 0;
      maxAvalanche = 0;

      // Preload the pile so readers see the self-organized state immediately.
      for (var i = 0; i < N * N * 6; i++) addGrain(false, false);
      marks.fill(0);
    }

    function enqueue(q, idx) {
      if (heights[idx] >= 4) q.push(idx);
    }

    function addGrain(record, clearMarks) {
      if (record === void 0) record = true;
      if (clearMarks === void 0) clearMarks = true;
      if (clearMarks) marks.fill(0);
      var q = [];
      var idx = (Math.random() * heights.length) | 0;
      heights[idx]++;
      enqueue(q, idx);

      var topplings = 0;
      for (var head = 0; head < q.length; head++) {
        var cell = q[head];
        if (heights[cell] < 4) continue;
        heights[cell] -= 4;
        marks[cell] = 1;
        topplings++;

        var x = cell % N;
        var y = (cell / N) | 0;
        var nidx;
        if (x > 0) { nidx = cell - 1; heights[nidx]++; enqueue(q, nidx); }
        if (x < N - 1) { nidx = cell + 1; heights[nidx]++; enqueue(q, nidx); }
        if (y > 0) { nidx = cell - N; heights[nidx]++; enqueue(q, nidx); }
        if (y < N - 1) { nidx = cell + N; heights[nidx]++; enqueue(q, nidx); }
      }

      if (record) {
        totalDrops++;
        lastAvalanche = topplings;
        if (topplings > 0) {
          avalancheCounts[topplings] = (avalancheCounts[topplings] || 0) + 1;
          if (topplings > maxAvalanche) maxAvalanche = topplings;
        }
      }
    }

    function renderPile() {
      for (var i = 0; i < heights.length; i++) {
        var o = i << 2;
        var v = heights[i];
        if (marks[i]) {
          pixels[o] = 175; pixels[o + 1] = 42; pixels[o + 2] = 43;
        } else if (v === 0) {
          pixels[o] = 247; pixels[o + 1] = 243; pixels[o + 2] = 236;
        } else if (v === 1) {
          pixels[o] = 213; pixels[o + 1] = 196; pixels[o + 2] = 158;
        } else if (v === 2) {
          pixels[o] = 169; pixels[o + 1] = 128; pixels[o + 2] = 80;
        } else {
          pixels[o] = 95; pixels[o + 1] = 74; pixels[o + 2] = 52;
        }
        pixels[o + 3] = 255;
      }
      octx.putImageData(img, 0, 0);
      ctx.drawImage(off, 0, 0, N, N, 0, 0, display, display);
    }

    function renderHistogram() {
      var w = hist.width, h = hist.height;
      var padL = 34, padR = 12, padT = 24, padB = 32;
      var plotW = w - padL - padR;
      var plotH = h - padT - padB;
      hctx.clearRect(0, 0, w, h);
      hctx.fillStyle = "rgba(241, 237, 229, 0.7)";
      hctx.fillRect(0, 0, w, h);

      hctx.strokeStyle = "rgba(112, 101, 89, 0.35)";
      hctx.lineWidth = 1;
      hctx.beginPath();
      hctx.moveTo(padL, padT);
      hctx.lineTo(padL, padT + plotH);
      hctx.lineTo(padL + plotW, padT + plotH);
      hctx.stroke();

      var sizes = Object.keys(avalancheCounts).map(Number).filter(function (s) { return s > 0; });
      if (sizes.length > 0) {
        var maxS = Math.max.apply(null, sizes);
        var maxC = 1;
        for (var i = 0; i < sizes.length; i++) maxC = Math.max(maxC, avalancheCounts[sizes[i]]);
        var logMaxS = Math.log10(Math.max(2, maxS));
        var logMaxC = Math.log10(Math.max(2, maxC));

        hctx.fillStyle = "rgba(43, 108, 176, 0.9)";
        for (var j = 0; j < sizes.length; j++) {
          var s = sizes[j];
          var c = avalancheCounts[s];
          var x = padL + Math.log10(s) / logMaxS * plotW;
          var y = padT + (1 - Math.log10(c) / logMaxC) * plotH;
          hctx.beginPath();
          hctx.arc(x, y, 2.2, 0, Math.PI * 2);
          hctx.fill();
        }
      }

      hctx.fillStyle = "rgba(51, 51, 51, 0.78)";
      hctx.font = "12px serif";
      hctx.textAlign = "left";
      hctx.fillText(tr("avalanche sizes", "tamaños de avalancha"), padL, 15);
      var sizeLabel = tr("size", "tamaño");
      hctx.fillText(sizeLabel, padL + plotW - (ES ? hctx.measureText(sizeLabel).width : 22), h - 9);
      hctx.save();
      hctx.translate(11, padT + plotH / 2 + 22);
      hctx.rotate(-Math.PI / 2);
      hctx.fillText(tr("count", "cantidad"), 0, 0);
      hctx.restore();
    }

    function render() {
      renderPile();
      renderHistogram();
      var grainsPerFrame = parseInt(speed.value, 10) || 1;
      var pace = grainsPerFrame <= 3 ? tr("slow", "lento") : grainsPerFrame <= 18 ? tr("steady", "parejo") : tr("fast", "rápido");
      speedWrap.label.textContent = tr("drive speed = ", "velocidad de carga = ") + grainsPerFrame +
        tr(" grains/frame  (", " granos/cuadro  (") + pace + ")";
      readout.textContent = tr("drops = ", "granos tirados = ") + num(totalDrops, 0) +
        tr(" · last avalanche = ", " · última avalancha = ") + num(lastAvalanche, 0) +
        tr(" · max = ", " · máx. = ") + num(maxAvalanche, 0);
    }

    function loop() {
      var grains = clamp(parseInt(speed.value, 10) || 1, 1, 80);
      marks.fill(0);
      for (var i = 0; i < grains; i++) addGrain(true, false);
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

    playBtn.addEventListener("click", function () {
      running = !running;
      playBtn.textContent = running ? tr("Pause", "Pausar") : tr("Run", "Correr");
      sync();
    });
    stepBtn.addEventListener("click", function () {
      addGrain(true);
      render();
    });
    resetBtn.addEventListener("click", function () {
      reset();
      render();
    });
    speed.addEventListener("input", render);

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
      playBtn.textContent = tr("Run", "Correr");
    }

    reset();
    render();
    sync();
  }

  function init() {
    var nodes = document.querySelectorAll(".sandpile-sim");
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
