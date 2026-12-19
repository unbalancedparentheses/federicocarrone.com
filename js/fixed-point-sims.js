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

  var W = 680, H = 380;
  var SCALE = 3840 / W;
  var ink = "#34312e", muted = "rgba(52,49,46,.58)";
  var red = "#b94642", blue = "#3f6f7d", tan = "#d8ccb9", green = "#677f52";

  function canvas(label, h) {
    var logicalH = h || H;
    var c = document.createElement("canvas");
    c.width = Math.round(W * SCALE);
    c.height = Math.round(logicalH * SCALE);
    c.style.aspectRatio = W + " / " + logicalH;
    c.dataset.logicalWidth = String(W);
    c.dataset.logicalHeight = String(logicalH);
    c.setAttribute("role", "img");
    c.setAttribute("aria-label", label);
    return c;
  }

  function context(c) {
    var ctx = c.getContext("2d");
    ctx.scale(SCALE, SCALE);
    return ctx;
  }

  function clear(ctx, c) {
    var w = parseFloat(c.dataset.logicalWidth) || W;
    var h = parseFloat(c.dataset.logicalHeight) || H;
    // Transparent: the figure sits on the paper, not in a box.
    ctx.clearRect(0, 0, w, h);
  }

  function axes(ctx, x, y, w, h, xl, yl) {
    ctx.strokeStyle = "rgba(90,82,74,.45)";
    ctx.lineWidth = 1.5;
    ctx.beginPath();
    ctx.moveTo(x, y + h); ctx.lineTo(x + w, y + h);
    ctx.moveTo(x, y + h); ctx.lineTo(x, y);
    ctx.stroke();
    ctx.fillStyle = muted;
    ctx.font = "15px Georgia, serif";
    if (xl) ctx.fillText(xl, x + w - 48, y + h + 28);
    if (yl) { ctx.save(); ctx.translate(x - 36, y + 84); ctx.rotate(-Math.PI / 2); ctx.fillText(yl, 0, 0); ctx.restore(); }
  }

  function label(ctx, text, x, y, color) {
    ctx.fillStyle = color || ink;
    ctx.font = "16px Georgia, serif";
    ctx.fillText(text, x, y);
  }

  function line(ctx, pts, color, width) {
    ctx.strokeStyle = color; ctx.lineWidth = width || 2;
    ctx.beginPath();
    for (var i = 0; i < pts.length; i++) {
      if (i === 0) ctx.moveTo(pts[i][0], pts[i][1]);
      else ctx.lineTo(pts[i][0], pts[i][1]);
    }
    ctx.stroke();
  }

  function row(parent, title, min, max, step, value, onInput) {
    var wrap = document.createElement("label");
    wrap.className = "fps-row";
    var lab = document.createElement("span");
    lab.className = "fps-label";
    var input = document.createElement("input");
    input.type = "range";
    input.min = min; input.max = max; input.step = step; input.value = value;
    wrap.appendChild(lab); wrap.appendChild(input); parent.appendChild(wrap);
    input.addEventListener("input", onInput);
    return { title: title, label: lab, input: input };
  }

  function controls(mount) {
    var div = document.createElement("div");
    div.className = "fps-controls";
    mount.appendChild(div);
    return div;
  }

  function button(parent, text, onClick) {
    var btn = document.createElement("button");
    btn.type = "button";
    btn.textContent = text;
    btn.addEventListener("click", onClick);
    parent.appendChild(btn);
    return btn;
  }

  function buttonBar(parent) {
    var div = document.createElement("div");
    div.className = "fps-buttons";
    parent.appendChild(div);
    return div;
  }

  function buildContraction(mount) {
    var c = canvas(tr("Several initial values converging to a fixed point under x maps to (x plus 1) over 2", "Varios valores iniciales que convergen a un punto fijo bajo x se mapea a (x más 1) sobre 2"), 340);
    mount.appendChild(c);
    var ctx = context(c);
    var ct = controls(mount);
    var bar = buttonBar(ct);
    var step = 18, playing = false;
    button(bar, tr("Replay iteration", "Repetí la iteración"), function () { step = 0; playing = true; tick(); });
    function draw(maxStep) {
      clear(ctx, c);
      var ox = 58, oy = 286, w = 570, h = 228;
      axes(ctx, ox, oy - h, w, h, "n", "x");
      var starts = [-0.5, 0.15, 1.75], colors = [red, blue, green];
      for (var s = 0; s < starts.length; s++) {
        var x = starts[s], pts = [];
        for (var n = 0; n <= maxStep; n++) {
          var px = ox + n / 18 * w;
          var py = oy - (x + 0.8) / 2.7 * h;
          pts.push([px, py]);
          x = (x + 1) / 2;
        }
        line(ctx, pts, colors[s], 2.5);
      }
      var y1 = oy - (1 + 0.8) / 2.7 * h;
      ctx.setLineDash([6, 5]); line(ctx, [[ox, y1], [ox + w, y1]], "rgba(52,49,46,.45)", 1.5); ctx.setLineDash([]);
      label(ctx, tr("fixed point x* = 1", "punto fijo x* = 1"), ox + w - 128, y1 - 8);
      label(ctx, tr("Error halves every step: |x_n - 1| = 2^-n |x_0 - 1|", "El error se reduce a la mitad en cada paso: |x_n - 1| = 2^-n |x_0 - 1|"), 70, 38);
    }
    function tick() {
      draw(step);
      if (!playing) return;
      step += 1;
      if (step <= 18) setTimeout(tick, 170);
      else playing = false;
    }
    draw(step);
  }

  function buildStability(mount) {
    var c = canvas(tr("Logistic fixed point and derivative stability threshold", "Punto fijo logístico y umbral de estabilidad de la derivada"), 370);
    mount.appendChild(c);
    var ct = controls(mount);
    var read = document.createElement("div"); read.className = "fps-readout"; ct.appendChild(read);
    var rrow = row(ct, "r", 1.1, 4.0, 0.01, 2.6, draw);
    var bar = buttonBar(ct);
    var playing = false, raf = null;
    button(bar, tr("Play sweep", "Reproducir barrido"), function () {
      playing = !playing;
      this.textContent = playing ? tr("Pause", "Pausar") : tr("Play sweep", "Reproducir barrido");
      if (playing) tick();
    });
    button(bar, tr("Reset", "Reiniciá"), function () {
      playing = false; rrow.input.value = "2.6"; draw();
    });
    var ctx = context(c);
    function tick() {
      if (!playing) return;
      var v = parseFloat(rrow.input.value) + 0.012;
      if (v > 4.0) v = 1.1;
      rrow.input.value = v.toFixed(3);
      draw();
      raf = requestAnimationFrame(tick);
    }
    function draw() {
      var r = parseFloat(rrow.input.value);
      rrow.label.textContent = tr("growth r = ", "crecimiento r = ") + num(r, 2);
      var xs = 1 - 1 / r, st = Math.abs(2 - r);
      read.textContent = "x* = " + num(xs, 3) + "   |f'(x*)| = " + num(st, 3) + (st < 1 ? tr("   stable", "   estable") : tr("   unstable", "   inestable"));
      clear(ctx, c);
      var ox = 58, top = 54, w = 570, h = 120;
      axes(ctx, ox, top, w, h, "r", "x*");
      var pts = [];
      for (var i = 0; i <= 300; i++) {
        var rr = 1.1 + i / 300 * 2.9;
        pts.push([ox + (rr - 1.1) / 2.9 * w, top + h - (1 - 1 / rr) * h]);
      }
      line(ctx, pts, blue, 2.5);
      var xcur = ox + (r - 1.1) / 2.9 * w;
      ctx.strokeStyle = red; ctx.beginPath(); ctx.moveTo(xcur, top); ctx.lineTo(xcur, top + h); ctx.stroke();
      var top2 = 230;
      axes(ctx, ox, top2, w, 90, "r", "|f'|");
      pts = [];
      for (i = 0; i <= 300; i++) {
        rr = 1.1 + i / 300 * 2.9;
        var yy = Math.min(2, Math.abs(2 - rr));
        pts.push([ox + (rr - 1.1) / 2.9 * w, top2 + 90 - yy / 2 * 90]);
      }
      line(ctx, pts, red, 2.5);
      var ycrit = top2 + 90 - 1 / 2 * 90;
      ctx.setLineDash([5, 5]); line(ctx, [[ox, ycrit], [ox + w, ycrit]], muted, 1.2); ctx.setLineDash([]);
      label(ctx, "|f'(x*)| = 1", ox + 8, ycrit - 8);
    }
    draw();
  }

  function buildCobweb(mount) {
    var c = canvas(tr("Cobweb diagram for the logistic map showing iteration between y equals f of x and y equals x", "Diagrama de telaraña del mapa logístico que muestra la iteración entre y igual a f de x e y igual a x"), 390);
    mount.appendChild(c);
    var ct = controls(mount);
    var rrow = row(ct, "r", 1.5, 4.0, 0.01, 2.8, draw);
    var xrow = row(ct, "x0", 0.05, 0.95, 0.01, 0.22, draw);
    var bar = buttonBar(ct);
    var steps = 32, playing = false;
    button(bar, tr("Replay cobweb", "Repetí la telaraña"), function () { steps = 0; playing = true; tick(); });
    var ctx = context(c);
    function map(r, x) { return r * x * (1 - x); }
    function sx(x) { return 70 + x * 520; }
    function sy(y) { return 328 - y * 260; }
    function draw() {
      var r = parseFloat(rrow.input.value), x = parseFloat(xrow.input.value);
      rrow.label.textContent = tr("growth r = ", "crecimiento r = ") + num(r, 2);
      xrow.label.textContent = tr("initial x0 = ", "x0 inicial = ") + num(x, 2);
      clear(ctx, c);
      axes(ctx, 70, 68, 520, 260, "x", "f(x)");
      var diag = [], curve = [];
      for (var i = 0; i <= 240; i++) {
        var xx = i / 240;
        diag.push([sx(xx), sy(xx)]);
        curve.push([sx(xx), sy(map(r, xx))]);
      }
      line(ctx, diag, "rgba(52,49,46,.45)", 1.5);
      line(ctx, curve, blue, 2.5);
      var pts = [], y = 0;
      pts.push([sx(x), sy(0)]);
      for (i = 0; i < steps; i++) {
        y = map(r, x);
        pts.push([sx(x), sy(y)]);
        pts.push([sx(y), sy(y)]);
        x = y;
      }
      line(ctx, pts, red, 2);
      label(ctx, tr("cobweb: vertical to f(x), horizontal to y = x", "telaraña: vertical hasta f(x), horizontal hasta y = x"), 78, 42);
    }
    function tick() {
      draw();
      if (!playing) return;
      steps += 1;
      if (steps <= 32) setTimeout(tick, 130);
      else playing = false;
    }
    draw();
  }

  function buildLogistic(mount) {
    var c = canvas(tr("Logistic map bifurcation diagram with selected parameter", "Diagrama de bifurcación del mapa logístico con el parámetro elegido"), 390);
    mount.appendChild(c);
    var ct = controls(mount);
    var rrow = row(ct, "r", 2.5, 4.0, 0.001, 3.55, draw);
    var bar = buttonBar(ct);
    var playing = false;
    button(bar, tr("Play sweep", "Reproducir barrido"), function () {
      playing = !playing;
      this.textContent = playing ? tr("Pause", "Pausar") : tr("Play sweep", "Reproducir barrido");
      if (playing) tick();
    });
    button(bar, tr("Reset", "Reiniciá"), function () {
      playing = false; rrow.input.value = "3.55"; draw();
    });
    var ctx = context(c);
    var pts = [];
    for (var i = 0; i < 950; i++) {
      var r = 2.5 + i / 949 * 1.5;
      var x = 0.5;
      for (var t = 0; t < 500; t++) x = r * x * (1 - x);
      for (t = 0; t < 90; t++) {
        x = r * x * (1 - x);
        pts.push([r, x]);
      }
    }
    function draw() {
      var rcur = parseFloat(rrow.input.value);
      rrow.label.textContent = tr("highlighted r = ", "r marcado = ") + num(rcur, 3);
      clear(ctx, c);
      var ox = 58, oy = 330, w = 570, h = 260;
      axes(ctx, ox, oy - h, w, h, "r", tr("long-run x", "x a largo plazo"));
      ctx.fillStyle = "rgba(52,49,46,.28)";
      for (var j = 0; j < pts.length; j++) {
        var px = ox + (pts[j][0] - 2.5) / 1.5 * w;
        var py = oy - pts[j][1] * h;
        ctx.fillRect(px, py, 1, 1);
      }
      var xcur = ox + (rcur - 2.5) / 1.5 * w;
      ctx.strokeStyle = red; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(xcur, oy); ctx.lineTo(xcur, oy - h); ctx.stroke();
      label(ctx, tr("one branch -> two -> four -> chaos with windows", "una rama -> dos -> cuatro -> caos con ventanas"), 70, 36);
    }
    function tick() {
      if (!playing) return;
      var v = parseFloat(rrow.input.value) + 0.004;
      if (v > 4.0) v = 2.5;
      rrow.input.value = v.toFixed(3);
      draw();
      requestAnimationFrame(tick);
    }
    draw();
  }

  function buildFeigenbaum(mount) {
    var c = canvas(tr("Period-doubling intervals shrinking toward Feigenbaum's constant", "Intervalos de duplicación de período que se achican hacia la constante de Feigenbaum"), 330);
    mount.appendChild(c);
    var ctx = context(c);
    var ct = controls(mount);
    var bar = buttonBar(ct);
    var reveal = 4, playing = false;
    button(bar, tr("Replay bars", "Repetí las barras"), function () { reveal = 0; playing = true; tick(); });
    var rs = [3.0, 3.4494897428, 3.54409035, 3.5644072661, 3.5687594, 3.569691609];
    var ratios = [];
    for (var i = 2; i < rs.length; i++) ratios.push((rs[i - 1] - rs[i - 2]) / (rs[i] - rs[i - 1]));
    function draw() {
      clear(ctx, c);
      var ox = 62, oy = 270, w = 560, h = 200;
      axes(ctx, ox, oy - h, w, h, "n", tr("ratio", "cociente"));
      for (i = 0; i < Math.min(reveal, ratios.length); i++) {
        var bh = ratios[i] / 5.2 * h;
        ctx.fillStyle = i === ratios.length - 1 ? red : blue;
        ctx.fillRect(ox + 52 + i * 112, oy - bh, 54, bh);
        label(ctx, num(ratios[i], 3), ox + 48 + i * 112, oy - bh - 10);
      }
      var y = oy - 4.669 / 5.2 * h;
      ctx.setLineDash([6, 5]); line(ctx, [[ox, y], [ox + w, y]], ink, 1.2); ctx.setLineDash([]);
      label(ctx, "delta = 4.669...", ox + w - 118, y - 8);
      label(ctx, tr("successive period-doubling intervals shrink by a universal ratio", "cada intervalo de duplicación se achica en un cociente universal"), 70, 36);
    }
    function tick() {
      draw();
      if (!playing) return;
      reveal += 1;
      if (reveal <= ratios.length) setTimeout(tick, 500);
      else playing = false;
    }
    draw();
  }

  function buildCantor(mount) {
    var c = canvas(tr("Cantor set construction stage by stage", "Construcción del conjunto de Cantor etapa por etapa"), 320);
    mount.appendChild(c);
    var ct = controls(mount);
    var srow = row(ct, "stage", 0, 7, 1, 4, draw);
    var bar = buttonBar(ct);
    var playing = false;
    button(bar, tr("Play stages", "Reproducir etapas"), function () {
      playing = !playing;
      this.textContent = playing ? tr("Pause", "Pausar") : tr("Play stages", "Reproducir etapas");
      if (playing) tick();
    });
    button(bar, tr("Reset", "Reiniciá"), function () {
      playing = false; srow.input.value = "0"; draw();
    });
    var ctx = context(c);
    function tick() {
      if (!playing) return;
      var v = parseInt(srow.input.value, 10) + 1;
      if (v > 7) v = 0;
      srow.input.value = String(v);
      draw();
      setTimeout(tick, 650);
    }
    function draw() {
      var stage = parseInt(srow.input.value, 10);
      srow.label.textContent = tr("Cantor construction stage = ", "etapa de construcción de Cantor = ") + stage;
      clear(ctx, c);
      label(ctx, tr("remove the middle third; repeat on what remains", "quitá el tercio del medio; repetí con lo que queda"), 70, 36);
      var intervals = [[0, 1]];
      for (var n = 0; n <= stage; n++) {
        var y = 82 + n * 34;
        ctx.fillStyle = red;
        for (var i = 0; i < intervals.length; i++) {
          var a = intervals[i][0], b = intervals[i][1];
          ctx.fillRect(70 + a * 540, y, (b - a) * 540, 14);
        }
        var next = [];
        for (i = 0; i < intervals.length; i++) {
          a = intervals[i][0]; b = intervals[i][1];
          var third = (b - a) / 3;
          next.push([a, a + third], [b - third, b]);
        }
        intervals = next;
      }
      label(ctx, tr("dimension D = log(2) / log(3)", "dimensión D = log(2) / log(3)"), 70, 292);
    }
    draw();
  }

  function buildTent(mount) {
    var c = canvas(tr("Tent map stretch and fold separating nearby points", "El mapa tienda estira y pliega, y separa puntos cercanos"), 350);
    mount.appendChild(c);
    var ctx = context(c);
    var ct = controls(mount);
    var bar = buttonBar(ct);
    var maxStep = 28, playing = false;
    button(bar, tr("Replay separation", "Repetí la separación"), function () { maxStep = 1; playing = true; tick(); });
    function tent(x) { return 1 - 2 * Math.abs(x - 0.5); }
    function draw() {
      clear(ctx, c);
      var ox = 58, oy = 292, w = 570, h = 230;
      axes(ctx, ox, oy - h, w, h, tr("iteration", "iteración"), "x");
      for (var s = 0; s < 35; s++) {
        var x = 0.1000 + s * 0.000006;
        var pts = [];
        for (var n = 0; n <= maxStep; n++) {
          pts.push([ox + n / 28 * w, oy - x * h]);
          x = tent(x);
        }
        line(ctx, pts, "rgba(185,70,66,.22)", 1.2);
      }
      label(ctx, tr("nearby starts separate under repeated stretch and fold", "puntos cercanos se separan al estirar y plegar una y otra vez"), 70, 36);
    }
    function tick() {
      draw();
      if (!playing) return;
      maxStep += 1;
      if (maxStep <= 28) setTimeout(tick, 120);
      else playing = false;
    }
    draw();
  }

  // Looping explanatory figure: no controls, plays while on screen, pauses
  // off screen, and shows the finished state still for readers who ask for
  // reduced motion. `step(t)` advances by one frame and returns false when
  // the loop should hold and restart; `reset()` starts it over; `finish()`
  // jumps to the end state. Each must draw.
  function autoLoop(c, step, reset, finish, holdMs) {
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduce) { finish(); return; }
    var visible = false, raf = 0, holdUntil = 0;
    function frame(now) {
      raf = 0;
      if (!visible) return;
      if (holdUntil) {
        if (now < holdUntil) { raf = requestAnimationFrame(frame); return; }
        holdUntil = 0; reset();
      } else if (step() === false) {
        holdUntil = now + (holdMs || 2500);
      }
      raf = requestAnimationFrame(frame);
    }
    reset();
    if (!("IntersectionObserver" in window)) { visible = true; raf = requestAnimationFrame(frame); return; }
    new IntersectionObserver(function (entries) {
      visible = entries[0].isIntersecting;
      if (visible && !raf) raf = requestAnimationFrame(frame);
    }, { threshold: 0.25 }).observe(c);
  }

  function erfc(z) {
    var t = 1 / (1 + 0.5 * Math.abs(z));
    var r = t * Math.exp(-z * z - 1.26551223 + t * (1.00002368 + t * (0.37409196 + t * (0.09678418 +
      t * (-0.18628806 + t * (0.27886807 + t * (-1.13520398 + t * (1.48851587 +
      t * (-0.82215223 + t * 0.17087277)))))))));
    return z >= 0 ? r : 2 - r;
  }

  // Samples pile up and their survival curve P(X > x) is drawn on log-log
  // axes: the Pareto points fall on a straight line, the Gaussian-like ones
  // hold flat and then drop off a cliff.
  function buildPowerLaw(mount) {
    var c = canvas(tr("Samples accumulating on log-log axes: Pareto draws fall on a straight line, Gaussian-like draws bend down and vanish",
      "Muestras que se acumulan en ejes log-log: las de Pareto caen sobre una recta, las de tipo gaussiano se doblan y desaparecen"), 330);
    mount.appendChild(c);
    var ctx = context(c);
    var ox = 70, oy = 282, w = 560, h = 240, decades = 3, floor = 4.2;
    var alpha = 1.45, sigma = 40, perFrame = 45, total = 24000;
    var bins = [];
    for (var i = 0; i <= 26; i++) bins.push(Math.pow(10, i / 26 * decades));
    var seed = 7, pareto, gauss, n;
    function rand() { seed = (seed * 1664525 + 1013904223) >>> 0; return (seed + 0.5) / 4294967296; }
    function normal() { return Math.sqrt(-2 * Math.log(rand())) * Math.cos(2 * Math.PI * rand()); }
    function px(x) { return ox + Math.log10(x) / decades * w; }
    function py(p) { return oy - (Math.log10(p) + floor) / floor * h; }
    function add(k) {
      for (var j = 0; j < k && n < total; j++, n++) {
        var a = Math.pow(rand(), -1 / alpha), b = 1 + Math.abs(normal()) * sigma;
        for (var q = 0; q < bins.length; q++) {
          if (a > bins[q]) pareto[q]++;
          if (b > bins[q]) gauss[q]++;
        }
      }
    }
    function dots(counts, color) {
      ctx.fillStyle = color;
      for (var q = 0; q < bins.length; q++) {
        if (!counts[q]) continue;
        var p = counts[q] / n;
        if (Math.log10(p) < -floor) continue;
        ctx.beginPath(); ctx.arc(px(bins[q]), py(p), 3.4, 0, 2 * Math.PI); ctx.fill();
      }
    }
    function draw() {
      clear(ctx, c);
      axes(ctx, ox, oy - h, w, h, "log x", tr("log P(X > x)", "log P(X > x)"));
      var p1 = [], p2 = [];
      for (var k = 0; k <= 200; k++) {
        var x = Math.pow(10, k / 200 * decades);
        p1.push([px(x), py(Math.pow(x, -alpha))]);
        var g = erfc((x - 1) / (sigma * Math.SQRT2));
        if (Math.log10(g) >= -floor) p2.push([px(x), py(g)]);
      }
      ctx.globalAlpha = 0.28; line(ctx, p1, red, 2); line(ctx, p2, blue, 2); ctx.globalAlpha = 1;
      dots(pareto, red); dots(gauss, blue);
      ctx.fillStyle = red; ctx.fillRect(420, 34, 14, 3);
      label(ctx, tr("power law: straight line", "ley de potencia: recta"), 442, 41, red);
      ctx.fillStyle = blue; ctx.fillRect(420, 60, 14, 3);
      label(ctx, tr("thin tail: drops off", "cola liviana: se desploma"), 442, 67, blue);
      ctx.fillStyle = muted; ctx.font = "13px Georgia, serif";
      ctx.fillText(tr("samples: ", "muestras: ") + num(n, 0), ox + 8, oy + 28);
    }
    function reset() { seed = 7; n = 0; pareto = bins.map(function () { return 0; }); gauss = pareto.slice(); draw(); }
    function step() { add(perFrame); draw(); return n < total; }
    function finish() { reset(); add(total); draw(); }
    autoLoop(c, step, reset, finish, 3000);
  }

  function buildSampling(mount) {
    var c = canvas(tr("Running means for Gaussian and Pareto samples", "Medias acumuladas para muestras gaussianas y de Pareto"), 350);
    mount.appendChild(c);
    var ctx = context(c);
    var ct = controls(mount);
    var bar = buttonBar(ct);
    var reveal = 450, playing = false;
    button(bar, tr("Replay samples", "Repetí las muestras"), function () { reveal = 20; playing = true; tick(); });
    var seed = 11;
    function rand() { seed = (seed * 1664525 + 1013904223) >>> 0; return seed / 4294967296; }
    function normal() { return Math.sqrt(-2 * Math.log(Math.max(1e-8, rand()))) * Math.cos(2 * Math.PI * rand()); }
    var gsum = 0, psum = 0, g = [], p = [];
    for (var i = 1; i <= 4500; i++) {
      gsum += 1 + normal();
      psum += 1 / Math.pow(Math.max(1e-8, rand()), 1 / 1.35);
      if (i % 10 === 0) { g.push(gsum / i); p.push(psum / i); }
    }
    var maxP = Math.min(18, Math.max.apply(null, p));
    function draw() {
      clear(ctx, c);
      var ox = 58, oy = 292, w = 570, h = 230;
      axes(ctx, ox, oy - h, w, h, tr("samples", "muestras"), tr("running mean", "media acumulada"));
      var gp = [], pp = [];
      var upto = Math.min(reveal, g.length);
      for (i = 0; i < upto; i++) {
        gp.push([ox + i / (g.length - 1) * w, oy - (g[i] + 1) / 20 * h]);
        pp.push([ox + i / (p.length - 1) * w, oy - Math.min(maxP, p[i]) / maxP * h]);
      }
      line(ctx, gp, blue, 2.5); line(ctx, pp, red, 2.5);
      label(ctx, tr("Gaussian mean stabilizes", "la media gaussiana se estabiliza"), 76, 42, blue);
      label(ctx, tr("Pareto mean keeps jumping", "la media de Pareto sigue saltando"), 392, 42, red);
    }
    function tick() {
      draw();
      if (!playing) return;
      reveal += 8;
      if (reveal <= g.length) requestAnimationFrame(tick);
      else playing = false;
    }
    draw();
  }

  function buildErgodicity(mount) {
    var c = canvas(tr("Ensemble mean separating from median wealth path", "La media del ensamble se separa de la trayectoria mediana de riqueza"), 360);
    mount.appendChild(c);
    var ctx = context(c);
    var ct = controls(mount);
    var bar = buttonBar(ct);
    var reveal = 220, playing = false;
    button(bar, tr("Replay paths", "Repetí las trayectorias"), function () { reveal = 5; playing = true; tick(); });
    var seed = 22;
    function rand() { seed = (seed * 1103515245 + 12345) & 0x7fffffff; return seed / 0x80000000; }
    var paths = [], mean = [], median = [], nPaths = 180, steps = 220;
    for (var i = 0; i < nPaths; i++) paths.push([1]);
    for (var t = 1; t <= steps; t++) {
      var vals = [];
      for (i = 0; i < nPaths; i++) {
        var prev = paths[i][t - 1];
        var r = rand() < 0.012 ? -0.58 : 0.009;
        paths[i].push(prev * (1 + r));
        vals.push(paths[i][t]);
      }
      vals.sort(function (a, b) { return a - b; });
      var sum = vals.reduce(function (a, b) { return a + b; }, 0);
      mean.push(sum / vals.length);
      median.push(vals[Math.floor(vals.length / 2)]);
    }
    var maxY = Math.max.apply(null, mean.concat(median));
    function path(arr, upto) {
      var pts = [];
      var ox = 58, oy = 302, w = 570, h = 240;
      for (var j = 0; j < Math.min(upto, arr.length); j++) pts.push([ox + j / (arr.length - 1) * w, oy - arr[j] / maxY * h]);
      return pts;
    }
    function draw() {
      clear(ctx, c);
      var ox = 58, oy = 302, w = 570, h = 240;
      axes(ctx, ox, oy - h, w, h, tr("time", "tiempo"), tr("wealth", "riqueza"));
      line(ctx, path(mean, reveal), red, 3);
      line(ctx, path(median, reveal), blue, 3);
      label(ctx, tr("ensemble mean", "media del ensamble"), 430, 58, red);
      label(ctx, tr("median lived path", "trayectoria mediana vivida"), 430, 82, blue);
    }
    function tick() {
      draw();
      if (!playing) return;
      reveal += 4;
      if (reveal <= steps) requestAnimationFrame(tick);
      else playing = false;
    }
    draw();
  }

  function buildSmallDivisors(mount) {
    var c = canvas(tr("Small divisors for rational approximations", "Divisores pequeños para aproximaciones racionales"), 350);
    mount.appendChild(c);
    var ctx = context(c);
    var ct = controls(mount);
    var bar = buttonBar(ct);
    var reveal = 360, playing = false;
    button(bar, tr("Replay q", "Repetí q"), function () { reveal = 20; playing = true; tick(); });
    var phi = (1 + Math.sqrt(5)) / 2, easy = Math.sqrt(2) + 1 / 10000;
    var ox = 62, oy = 292, w = 560, h = 230;
    function pts(omega) {
      var out = [];
      for (var q = 1; q <= reveal; q++) {
        var v = Math.abs(q * omega - Math.round(q * omega));
        var lv = Math.log10(Math.max(1e-5, v));
        out.push([ox + q / 360 * w, oy - (lv + 5) / 5 * h]);
      }
      return out;
    }
    function draw() {
      clear(ctx, c);
      axes(ctx, ox, oy - h, w, h, "q", "log |q omega - p|");
      line(ctx, pts(phi), red, 2.5);
      line(ctx, pts(easy), blue, 2.5);
      label(ctx, tr("golden ratio avoids tiny denominators", "razón áurea: sin denominadores chicos"), 78, 42, red);
      label(ctx, tr("easier approximations dip lower", "aproximaciones fáciles: bajan más"), 398, 42, blue);
    }
    function tick() {
      draw();
      if (!playing) return;
      reveal += 5;
      if (reveal <= 360) requestAnimationFrame(tick);
      else playing = false;
    }
    draw();
  }

  function buildGaussMap(mount) {
    var c = canvas(tr("Gauss map generating continued fraction digits and an invariant density", "El mapa de Gauss genera los dígitos de la fracción continua y una densidad invariante"), 370);
    mount.appendChild(c);
    var ct = controls(mount);
    var xrow = row(ct, "x0", 0.08, 0.96, 0.01, 0.62, draw);
    var bar = buttonBar(ct);
    var steps = 22, playing = false;
    button(bar, tr("Replay orbit", "Repetí la órbita"), function () { steps = 1; playing = true; tick(); });
    button(bar, tr("Reset", "Reiniciá"), function () { playing = false; xrow.input.value = "0.62"; steps = 22; draw(); });
    var ctx = context(c);
    function G(x) { return (1 / x) % 1; }
    function sx(x) { return 58 + x * 270; }
    function sy(y) { return 302 - y * 220; }
    function draw() {
      var x = parseFloat(xrow.input.value);
      xrow.label.textContent = tr("initial x = ", "x inicial = ") + num(x, 2);
      clear(ctx, c);
      axes(ctx, 58, 82, 270, 220, "x", "G(x)");
      var pieces = 14;
      for (var n = 1; n <= pieces; n++) {
        var a = 1 / (n + 1), b = 1 / n, pts = [];
        for (var i = 1; i < 50; i++) {
          var xx = a + i / 50 * (b - a);
          pts.push([sx(xx), sy(G(xx))]);
        }
        line(ctx, pts, n % 2 ? blue : red, 1.4);
      }
      var orbit = [], digits = [], cur = x;
      for (i = 0; i < steps; i++) {
        orbit.push(cur);
        digits.push(Math.floor(1 / cur));
        cur = G(cur);
        if (cur < 1e-6) break;
      }
      for (i = 0; i < orbit.length; i++) {
        ctx.fillStyle = i === 0 ? red : green;
        ctx.beginPath(); ctx.arc(sx(orbit[i]), sy(G(orbit[i])), 3.5, 0, Math.PI * 2); ctx.fill();
      }
      label(ctx, tr("G(x) = fractional part of 1/x", "G(x) = parte fraccionaria de 1/x"), 68, 42);
      label(ctx, tr("continued-fraction digits: [", "dígitos de fracción continua: [") + digits.slice(0, 9).join(", ") + (digits.length > 9 ? ", ..." : "") + "]", 356, 108, ink);
      label(ctx, tr("the number-theory tool is itself a chaotic map", "esta herramienta aritmética es un mapa caótico"), 356, 142, muted);
      label(ctx, tr("invariant density: 1 / (log 2)(1 + x)", "densidad invariante: 1 / (log 2)(1 + x)"), 356, 176, muted);
    }
    function tick() {
      draw();
      if (!playing) return;
      steps += 1;
      if (steps <= 22) setTimeout(tick, 170);
      else playing = false;
    }
    draw();
  }

  function buildDiagonal(mount) {
    var c = canvas(tr("Diagonal self-reference fixed point", "Punto fijo de la autorreferencia diagonal"), 340);
    mount.appendChild(c);
    var ctx = context(c);
    var ct = controls(mount);
    var bar = buttonBar(ct);
    var step = 5, playing = false;
    button(bar, tr("Replay diagonal", "Repetí la diagonal"), function () { step = 0; playing = true; tick(); });
    function box(x, y, w, h, t, s) {
      ctx.fillStyle = "#fffdfa"; ctx.strokeStyle = red; ctx.lineWidth = 2.5;
      ctx.fillRect(x, y, w, h); ctx.strokeRect(x, y, w, h);
      label(ctx, t, x + 14, y + 28);
      label(ctx, s, x + 14, y + 52, muted);
    }
    function head(fx, fy, tx, ty) {
      var a = Math.atan2(ty - fy, tx - fx), s = 9;
      ctx.fillStyle = ink; ctx.beginPath();
      ctx.moveTo(tx, ty);
      ctx.lineTo(tx - s * Math.cos(a - 0.4), ty - s * Math.sin(a - 0.4));
      ctx.lineTo(tx - s * Math.cos(a + 0.4), ty - s * Math.sin(a + 0.4));
      ctx.closePath(); ctx.fill();
    }
    function seg(x1, y1, x2, y2) {
      ctx.strokeStyle = ink; ctx.lineWidth = 2.5;
      ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke();
      head(x1, y1, x2, y2);
    }
    function curve(x1, y1, cx, cy, x2, y2) {
      ctx.strokeStyle = ink; ctx.lineWidth = 2.5;
      ctx.beginPath(); ctx.moveTo(x1, y1); ctx.quadraticCurveTo(cx, cy, x2, y2); ctx.stroke();
      head(cx, cy, x2, y2);
    }
    function draw() {
      clear(ctx, c);
      label(ctx, tr("representation is fed back into evaluation", "la representación vuelve a entrar en la evaluación"), 40, 32);
      if (step >= 0) box(40, 70, 160, 66, tr("sentence", "oración"), tr("formula G", "fórmula G"));
      if (step >= 1) { box(260, 70, 150, 66, tr("code", "código"), tr("number <G>", "número <G>")); seg(200, 103, 258, 103); }
      if (step >= 2) { box(470, 70, 170, 66, tr("template", "plantilla"), "phi(x)"); seg(410, 103, 468, 103); }
      if (step >= 3) curve(555, 136, 560, 212, 470, 240);
      if (step >= 4) box(180, 240, 320, 64, tr("fixed point", "punto fijo"), "G <-> phi(<G>)");
      if (step >= 5) curve(180, 250, 108, 214, 120, 138);
    }
    function tick() {
      draw();
      if (!playing) return;
      step += 1;
      if (step <= 5) setTimeout(tick, 600);
      else playing = false;
    }
    draw();
  }

  function buildLawvere(mount) {
    var c = canvas(tr("Lawvere fixed point theorem as representation, evaluation, diagonalization, and fixed point", "El teorema del punto fijo de Lawvere como representación, evaluación, diagonalización y punto fijo"), 360);
    mount.appendChild(c);
    var ctx = context(c);
    var ct = controls(mount);
    var bar = buttonBar(ct);
    var step = 4, playing = false;
    button(bar, tr("Replay theorem", "Repetí el teorema"), function () { step = 0; playing = true; tick(); });
    function box(x, y, w, h, title, sub, color) {
      ctx.fillStyle = "#fffdfa"; ctx.strokeStyle = color || red; ctx.lineWidth = 2.4;
      ctx.fillRect(x, y, w, h); ctx.strokeRect(x, y, w, h);
      label(ctx, title, x + 14, y + 28, ink);
      label(ctx, sub, x + 14, y + 52, muted);
    }
    function arrow(x1, y1, x2, y2, text) {
      ctx.strokeStyle = ink; ctx.lineWidth = 2.2;
      ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke();
      var a = Math.atan2(y2 - y1, x2 - x1), s = 8;
      ctx.fillStyle = ink; ctx.beginPath();
      ctx.moveTo(x2, y2);
      ctx.lineTo(x2 - s * Math.cos(a - 0.45), y2 - s * Math.sin(a - 0.45));
      ctx.lineTo(x2 - s * Math.cos(a + 0.45), y2 - s * Math.sin(a + 0.45));
      ctx.closePath(); ctx.fill();
      if (text) label(ctx, text, (x1 + x2) / 2 - 30, (y1 + y2) / 2 - 8, muted);
    }
    function draw() {
      clear(ctx, c);
      label(ctx, tr("Lawvere: enough representation forces fixed points", "Lawvere: suficiente representación fuerza puntos fijos"), 44, 34);
      if (step >= 0) box(44, 78, 170, 70, tr("represent", "representar"), tr("a -> function A -> B", "a -> función A -> B"), red);
      if (step >= 1) { box(258, 78, 160, 70, tr("evaluate", "evaluar"), "phi(a)(a)", blue); arrow(214, 113, 256, 113, ""); }
      if (step >= 2) { box(468, 78, 160, 70, tr("transform", "transformar"), "alpha: B -> B", green); arrow(418, 113, 466, 113, ""); }
      if (step >= 3) {
        ctx.strokeStyle = ink; ctx.lineWidth = 2.2;
        ctx.beginPath(); ctx.moveTo(548, 148); ctx.quadraticCurveTo(548, 242, 358, 244); ctx.stroke();
        arrow(394, 244, 356, 244, "diagonal");
        box(160, 214, 196, 72, tr("fixed point", "punto fijo"), "b = alpha(b)", red);
      }
      if (step >= 4) label(ctx, tr("If alpha has no fixed point, complete self-representation is impossible.", "Si alpha no tiene punto fijo, la autorrepresentación completa es imposible."), 62, 326, muted);
    }
    function tick() {
      draw();
      if (!playing) return;
      step += 1;
      if (step <= 4) setTimeout(tick, 620);
      else playing = false;
    }
    draw();
  }

  function buildRecursive(mount) {
    var c = canvas(tr("Recursive type unfolding as a functor fixed point", "Despliegue de un tipo recursivo como punto fijo de un funtor"), 340);
    mount.appendChild(c);
    var ct = controls(mount);
    var drow = row(ct, "depth", 0, 6, 1, 3, draw);
    var bar = buttonBar(ct);
    var playing = false;
    button(bar, tr("Play unfolding", "Reproducir despliegue"), function () {
      playing = !playing;
      this.textContent = playing ? tr("Pause", "Pausar") : tr("Play unfolding", "Reproducir despliegue");
      if (playing) tick();
    });
    button(bar, tr("Reset", "Reiniciá"), function () {
      playing = false; drow.input.value = "0"; draw();
    });
    var ctx = context(c);
    function tick() {
      if (!playing) return;
      var v = parseInt(drow.input.value, 10) + 1;
      if (v > 6) v = 0;
      drow.input.value = String(v);
      draw();
      setTimeout(tick, 700);
    }
    function draw() {
      var depth = parseInt(drow.input.value, 10);
      drow.label.textContent = tr("unfold list fixed point depth = ", "profundidad del despliegue de la lista = ") + depth;
      clear(ctx, c);
      label(ctx, "List(A) = 1 + A x List(A)", 70, 42);
      var x = 70, y = 145;
      for (var i = 0; i < depth; i++) {
        ctx.fillStyle = "#fffdfa"; ctx.strokeStyle = red; ctx.lineWidth = 2;
        ctx.fillRect(x + i * 78, y, 58, 48); ctx.strokeRect(x + i * 78, y, 58, 48);
        label(ctx, "A", x + 20 + i * 78, y + 30);
        ctx.strokeStyle = ink; ctx.beginPath(); ctx.moveTo(x + 58 + i * 78, y + 24); ctx.lineTo(x + 78 + i * 78, y + 24); ctx.stroke();
      }
      ctx.fillStyle = tan; ctx.strokeStyle = ink;
      ctx.fillRect(x + depth * 78, y, 78, 48); ctx.strokeRect(x + depth * 78, y, 78, 48);
      label(ctx, tr("empty", "vacía"), x + 12 + depth * 78, y + 30);
      label(ctx, tr("finite data is built by repeatedly unfolding one layer", "los datos finitos se arman desplegando una capa por vez"), 70, 270);
    }
    draw();
  }

  function buildBranchingCriticality(mount) {
    var c = canvas(tr("Branching process activity below, at, and above critical branching ratio", "Actividad de un proceso de ramificación por debajo, en y por encima de la razón de ramificación crítica"), 360);
    mount.appendChild(c);
    var ct = controls(mount);
    var srow = row(ct, "sigma", 0.55, 1.35, 0.01, 1.00, draw);
    var bar = buttonBar(ct);
    var playing = false;
    button(bar, tr("Play ratio", "Reproducir razón"), function () {
      playing = !playing;
      this.textContent = playing ? tr("Pause", "Pausar") : tr("Play ratio", "Reproducir razón");
      if (playing) tick();
    });
    button(bar, tr("Reset", "Reiniciá"), function () {
      playing = false; srow.input.value = "1.00"; draw();
    });
    var ctx = context(c);
    function wave(sigma, start) {
      var arr = [start], z = start;
      for (var t = 1; t <= 42; t++) {
        var noise = 0.84 + 0.28 * Math.sin(t * 1.7 + start) + 0.10 * Math.cos(t * 0.41 + sigma * 9);
        z = Math.max(0.02, z * sigma * noise);
        if (sigma > 1.08) z = Math.min(80, z);
        arr.push(z);
      }
      return arr;
    }
    function draw() {
      var sigma = parseFloat(srow.input.value);
      srow.label.textContent = tr("branching ratio sigma = ", "razón de ramificación sigma = ") + num(sigma, 2);
      clear(ctx, c);
      var ox = 58, oy = 300, w = 570, h = 238;
      axes(ctx, ox, oy - h, w, h, tr("time", "tiempo"), tr("activity", "actividad"));
      var starts = [1.1, 1.6, 2.3, 3.1, 4.4];
      var colors = ["rgba(185,70,66,.32)", "rgba(63,111,125,.38)", "rgba(103,127,82,.38)", "rgba(185,70,66,.48)", "rgba(52,49,46,.35)"];
      for (var s = 0; s < starts.length; s++) {
        var arr = wave(sigma, starts[s]);
        var max = sigma > 1.08 ? 80 : 16;
        var pts = [];
        for (var i = 0; i < arr.length; i++) pts.push([ox + i / 42 * w, oy - Math.min(max, arr[i]) / max * h]);
        line(ctx, pts, colors[s], 2);
      }
      var state = sigma < 0.94 ? tr("subcritical: shocks die", "subcrítico: los shocks se apagan") : (sigma > 1.06 ? tr("supercritical: runaway risk", "supercrítico: riesgo de desborde") : tr("critical edge: broad avalanches", "borde crítico: avalanchas de muchas escalas"));
      label(ctx, state, 70, 42, sigma < 0.94 ? blue : (sigma > 1.06 ? red : green));
      label(ctx, tr("sigma < 1 dies, sigma > 1 explodes, sigma = 1 propagates", "sigma < 1 se apaga, sigma > 1 explota, sigma = 1 se propaga"), 70, 326, muted);
    }
    function tick() {
      if (!playing) return;
      var v = parseFloat(srow.input.value) + 0.006;
      if (v > 1.35) v = 0.55;
      srow.input.value = v.toFixed(2);
      draw();
      requestAnimationFrame(tick);
    }
    draw();
  }

  function buildWaddingtonLandscape(mount) {
    var c = canvas(tr("Waddington-style potential landscape splitting from one cell-fate basin into two", "Paisaje de potencial al estilo Waddington que pasa de una cuenca de destino celular a dos"), 360);
    mount.appendChild(c);
    var ct = controls(mount);
    var rrow = row(ct, "r", -1.20, 1.40, 0.01, 0.65, draw);
    var bar = buttonBar(ct);
    var playing = false;
    button(bar, tr("Play split", "Reproducir división"), function () {
      playing = !playing;
      this.textContent = playing ? tr("Pause", "Pausar") : tr("Play split", "Reproducir división");
      if (playing) tick();
    });
    button(bar, tr("Reset", "Reiniciá"), function () {
      playing = false; rrow.input.value = "0.65"; draw();
    });
    var ctx = context(c);
    function V(x, r) { return x * x * x * x - r * x * x; }
    function draw() {
      var r = parseFloat(rrow.input.value);
      rrow.label.textContent = tr("developmental parameter r = ", "parámetro de desarrollo r = ") + num(r, 2);
      clear(ctx, c);
      var ox = 58, oy = 292, w = 570, h = 230;
      axes(ctx, ox, oy - h, w, h, tr("cell state x", "estado x"), tr("landscape V", "paisaje V"));
      var vals = [], minv = Infinity, maxv = -Infinity;
      for (var i = 0; i <= 300; i++) {
        var x = -1.8 + i / 300 * 3.6;
        var v = V(x, r);
        vals.push([x, v]);
        minv = Math.min(minv, v);
        maxv = Math.max(maxv, v);
      }
      var pad = (maxv - minv) * 0.12 || 1;
      minv -= pad; maxv += pad;
      var pts = vals.map(function (p) {
        return [ox + (p[0] + 1.8) / 3.6 * w, oy - (p[1] - minv) / (maxv - minv) * h];
      });
      line(ctx, pts, blue, 3);
      var y0 = oy - (V(0, r) - minv) / (maxv - minv) * h;
      ctx.fillStyle = r < 0 ? green : red;
      ctx.beginPath(); ctx.arc(ox + w / 2, y0, 5, 0, Math.PI * 2); ctx.fill();
      if (r > 0) {
        var m = Math.sqrt(r / 2);
        [-m, m].forEach(function (x) {
          var y = oy - (V(x, r) - minv) / (maxv - minv) * h;
          ctx.fillStyle = green;
          ctx.beginPath(); ctx.arc(ox + (x + 1.8) / 3.6 * w, y, 6, 0, Math.PI * 2); ctx.fill();
        });
      }
      var state = r < 0 ? tr("one basin: one stable fate", "una cuenca: un solo destino estable") : tr("two basins: one progenitor splits into two fates", "dos cuencas: un progenitor se divide en dos destinos");
      label(ctx, state, 70, 42, r < 0 ? green : red);
      label(ctx, "V(x;r) = x^4 - r x^2", 70, 326, muted);
    }
    function tick() {
      if (!playing) return;
      var v = parseFloat(rrow.input.value) + 0.012;
      if (v > 1.40) v = -1.20;
      rrow.input.value = v.toFixed(2);
      draw();
      requestAnimationFrame(tick);
    }
    draw();
  }

  function buildMarketReflexivity(mount) {
    var c = canvas(tr("Reflexive price and belief feedback with stable and unstable regimes", "Retroalimentación reflexiva entre precio y creencia, con regímenes estables e inestables"), 360);
    mount.appendChild(c);
    var ct = controls(mount);
    var frow = row(ct, "feedback", 0.15, 1.25, 0.01, 0.62, draw);
    var bar = buttonBar(ct);
    var playing = false;
    button(bar, tr("Play feedback", "Reproducir retroalimentación"), function () {
      playing = !playing;
      this.textContent = playing ? tr("Pause", "Pausar") : tr("Play feedback", "Reproducir retroalimentación");
      if (playing) tick();
    });
    button(bar, tr("Reset", "Reiniciá"), function () {
      playing = false; frow.input.value = "0.62"; draw();
    });
    var ctx = context(c);
    function simulate(g) {
      var p = 0.18, b = -0.12, prices = [], beliefs = [];
      for (var t = 0; t <= 92; t++) {
        prices.push(p); beliefs.push(b);
        var shock = t === 10 ? 0.18 : 0;
        var pn = 0.72 * p + g * b + shock;
        var bn = 0.68 * b + g * pn;
        p = Math.max(-1.3, Math.min(1.3, pn));
        b = Math.max(-1.3, Math.min(1.3, bn));
      }
      return { p: prices, b: beliefs };
    }
    function draw() {
      var g = parseFloat(frow.input.value);
      frow.label.textContent = tr("reflexive feedback = ", "retroalimentación reflexiva = ") + num(g, 2);
      clear(ctx, c);
      var ox = 58, oy = 298, w = 570, h = 230;
      axes(ctx, ox, oy - h, w, h, tr("time", "tiempo"), tr("deviation", "desvío"));
      var sim = simulate(g);
      function pts(arr) {
        var out = [];
        for (var i = 0; i < arr.length; i++) out.push([ox + i / (arr.length - 1) * w, oy - (arr[i] + 1.3) / 2.6 * h]);
        return out;
      }
      var zero = oy - (0 + 1.3) / 2.6 * h;
      ctx.setLineDash([5, 5]); line(ctx, [[ox, zero], [ox + w, zero]], muted, 1.2); ctx.setLineDash([]);
      line(ctx, pts(sim.p), red, 2.7);
      line(ctx, pts(sim.b), blue, 2.7);
      label(ctx, tr("price", "precio"), 512, 54, red);
      label(ctx, tr("belief", "creencia"), 512, 78, blue);
      var state = g < 0.62 ? tr("damped", "amortiguado") : (g < 0.88 ? tr("near critical", "casi crítico") : tr("reflexive amplification", "amplificación reflexiva"));
      label(ctx, state + tr(": beliefs and prices update each other", ": creencias y precios se actualizan entre sí"), 70, 42, g < 0.62 ? blue : (g < 0.88 ? green : red));
    }
    function tick() {
      if (!playing) return;
      var v = parseFloat(frow.input.value) + 0.006;
      if (v > 1.25) v = 0.15;
      frow.input.value = v.toFixed(2);
      draw();
      requestAnimationFrame(tick);
    }
    draw();
  }

  function buildLeverageCascade(mount) {
    var c = canvas(tr("Leverage feedback cascade turning an initial price shock into forced selling and lower prices", "Cascada de apalancamiento que convierte un shock inicial de precio en ventas forzadas y precios más bajos"), 370);
    mount.appendChild(c);
    var ct = controls(mount);
    var lrow = row(ct, "leverage", 1.0, 8.0, 0.1, 4.0, draw);
    var qrow = row(ct, "liquidity", 0.15, 1.20, 0.01, 0.55, draw);
    var bar = buttonBar(ct);
    var playing = false;
    button(bar, tr("Play stress", "Reproducir estrés"), function () {
      playing = !playing;
      this.textContent = playing ? tr("Pause", "Pausar") : tr("Play stress", "Reproducir estrés");
      if (playing) tick();
    });
    button(bar, tr("Reset", "Reiniciá"), function () {
      playing = false; lrow.input.value = "4.0"; qrow.input.value = "0.55"; draw();
    });
    var ctx = context(c);
    function simulate(lev, liq) {
      var price = 1.0, exposure = lev, target = lev, out = [];
      for (var t = 0; t <= 70; t++) {
        var shock = t === 8 ? -0.10 : 0;
        var equity = Math.max(0.05, 1 + exposure * (price - 1));
        var currentLev = exposure * price / equity;
        var forced = Math.max(0, currentLev - target) * 0.045;
        price = Math.max(0.35, price + shock - forced / liq + 0.012 * (1 - price));
        exposure = Math.max(0.2, exposure - forced);
        out.push({ price: price, forced: forced, lev: currentLev });
      }
      return out;
    }
    function draw() {
      var lev = parseFloat(lrow.input.value), liq = parseFloat(qrow.input.value);
      lrow.label.textContent = tr("initial leverage = ", "apalancamiento inicial = ") + num(lev, 1) + "x";
      qrow.label.textContent = tr("liquidity depth = ", "profundidad de liquidez = ") + num(liq, 2);
      clear(ctx, c);
      var ox = 58, oy = 292, w = 570, h = 230;
      axes(ctx, ox, oy - h, w, h, tr("time", "tiempo"), tr("normalized level", "nivel normalizado"));
      var sim = simulate(lev, liq);
      function pts(key, min, max) {
        var arr = [];
        for (var i = 0; i < sim.length; i++) arr.push([ox + i / (sim.length - 1) * w, oy - (sim[i][key] - min) / (max - min) * h]);
        return arr;
      }
      line(ctx, pts("price", 0.35, 1.04), red, 2.8);
      line(ctx, pts("lev", 0, 10), blue, 2.2);
      line(ctx, pts("forced", 0, 0.22), green, 2.2);
      label(ctx, tr("price", "precio"), 510, 56, red);
      label(ctx, tr("leverage", "apalancamiento"), 510, 80, blue);
      label(ctx, tr("forced selling", "ventas forzadas"), 510, 104, green);
      var fragile = lev / liq > 7.5;
      label(ctx, fragile ? tr("fragile: price impact forces more selling", "frágil: el impacto en el precio fuerza más ventas") : tr("contained: feedback is absorbed", "contenido: la retroalimentación se absorbe"), 70, 42, fragile ? red : green);
    }
    function tick() {
      if (!playing) return;
      var v = parseFloat(lrow.input.value) + 0.045;
      if (v > 8.0) v = 1.0;
      lrow.input.value = v.toFixed(1);
      draw();
      requestAnimationFrame(tick);
    }
    draw();
  }

  function buildVolatilityClustering(mount) {
    var c = canvas(tr("GARCH-like volatility clustering where large shocks raise future volatility", "Agrupamiento de volatilidad tipo GARCH, donde los shocks grandes suben la volatilidad futura"), 370);
    mount.appendChild(c);
    var ct = controls(mount);
    var arow = row(ct, "alpha", 0.02, 0.20, 0.01, 0.10, draw);
    var brow = row(ct, "beta", 0.60, 0.94, 0.01, 0.84, draw);
    var bar = buttonBar(ct);
    var seed = 3;
    button(bar, tr("New path", "Nueva trayectoria"), function () { seed += 7; draw(); });
    var ctx = context(c);
    function rnd(i) {
      var x = Math.sin((i + 1) * 12.9898 + seed * 78.233) * 43758.5453;
      return x - Math.floor(x);
    }
    function normal(i) {
      var u = Math.max(1e-6, rnd(i * 2)), v = Math.max(1e-6, rnd(i * 2 + 1));
      return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v);
    }
    function simulate(alpha, beta) {
      var omega = Math.max(0.00008, 0.0009 * (1 - alpha - beta));
      var sig2 = 0.0018, out = [];
      for (var t = 0; t < 170; t++) {
        var e = normal(t);
        var r = Math.sqrt(Math.max(0.00001, sig2)) * e;
        out.push({ r: r, s: Math.sqrt(sig2) });
        sig2 = omega + alpha * r * r + beta * sig2;
      }
      return out;
    }
    function draw() {
      var alpha = parseFloat(arow.input.value), beta = parseFloat(brow.input.value);
      arow.label.textContent = tr("shock feedback alpha = ", "retroalimentación de shocks alpha = ") + num(alpha, 2);
      brow.label.textContent = tr("volatility memory beta = ", "memoria de la volatilidad beta = ") + num(beta, 2);
      clear(ctx, c);
      var sim = simulate(alpha, beta);
      var ox = 58, oy = 294, w = 570, h = 232;
      axes(ctx, ox, oy - h, w, h, tr("time", "tiempo"), tr("return / volatility", "retorno / volatilidad"));
      var maxR = 0.18;
      var ret = [], vol = [];
      for (var i = 0; i < sim.length; i++) {
        var x = ox + i / (sim.length - 1) * w;
        ret.push([x, oy - (Math.max(-maxR, Math.min(maxR, sim[i].r)) + maxR) / (2 * maxR) * h]);
        vol.push([x, oy - Math.min(0.12, sim[i].s) / 0.12 * h]);
      }
      var zero = oy - h / 2;
      ctx.setLineDash([5, 5]); line(ctx, [[ox, zero], [ox + w, zero]], muted, 1.1); ctx.setLineDash([]);
      line(ctx, ret, red, 1.7);
      line(ctx, vol, blue, 2.6);
      label(ctx, tr("returns", "retornos"), 518, 58, red);
      label(ctx, tr("conditional volatility", "volatilidad condicional"), 420, 84, blue);
      label(ctx, "GARCH: sigma^2[t+1] = omega + alpha r[t]^2 + beta sigma^2[t]", 70, 42, ink);
      label(ctx, alpha + beta > 0.96 ? tr("persistent volatility clusters", "grupos de volatilidad persistentes") : tr("shorter volatility memory", "memoria de volatilidad más corta"), 70, 326, alpha + beta > 0.96 ? red : green);
    }
    draw();
  }

  // Shared by the volatility drag and Kelly simulations: a seeded uniform and normal.
  function seeded(seed) {
    var st = seed;
    function u() { st = (st * 1103515245 + 12345) & 0x7fffffff; return (st + 1) / 0x80000001; }
    function n() { return Math.sqrt(-2 * Math.log(u())) * Math.cos(2 * Math.PI * u()); }
    return { u: u, n: n };
  }

  function pct(x, d) { return num(100 * x, d) + "%"; }

  function buildVolatilityDrag(mount) {
    var c = canvas(tr("Wealth paths with the same average return and different volatility: the median path compounds below the average", "Trayectorias de riqueza con el mismo retorno promedio y distinta volatilidad: la trayectoria mediana se compone por debajo del promedio"), 400);
    mount.appendChild(c);
    var ct = controls(mount);
    var mrow = row(ct, "mu", 0, 0.2, 0.01, 0.1, draw);
    var srow = row(ct, "sigma", 0, 0.6, 0.01, 0.3, draw);
    var bar = buttonBar(ct);
    var seed = 11;
    button(bar, tr("New paths", "Nuevas trayectorias"), function () { seed += 13; draw(); });
    var ctx = context(c);
    var years = 30, nPaths = 400, shown = 40;
    function draw() {
      var mu = parseFloat(mrow.input.value), sigma = parseFloat(srow.input.value);
      mrow.label.textContent = tr("average annual return = ", "retorno anual promedio = ") + pct(mu, 0);
      srow.label.textContent = tr("volatility = ", "volatilidad = ") + pct(sigma, 0);
      var rng = seeded(seed), paths = [];
      for (var i = 0; i < nPaths; i++) {
        var w = [0];
        for (var t = 1; t <= years; t++) {
          var r = Math.max(-0.95, mu + sigma * rng.n());
          w.push(w[t - 1] + Math.log(1 + r));
        }
        paths.push(w);
      }
      var median = [];
      for (var t2 = 0; t2 <= years; t2++) {
        var col = paths.map(function (p) { return p[t2]; }).sort(function (a, b) { return a - b; });
        median.push(col[Math.floor(col.length / 2)]);
      }
      var avg = [];
      for (var t3 = 0; t3 <= years; t3++) avg.push(t3 * Math.log(1 + mu));
      var lo = Math.log(0.05), hi = Math.log(Math.pow(1.2, years) * 1.5);
      var ox = 70, oy = 330, w2 = 560, h = 250;
      clear(ctx, c);
      axes(ctx, ox, oy - h, w2, h, tr("years", "años"), tr("wealth (log scale)", "riqueza (escala log)"));
      function xy(t, v) { return [ox + t / years * w2, oy - (Math.max(lo, Math.min(hi, v)) - lo) / (hi - lo) * h]; }
      [0.1, 1, 10, 100].forEach(function (m) {
        var p0 = xy(0, Math.log(m));
        ctx.fillStyle = muted; ctx.font = "13px Georgia, serif";
        ctx.fillText("×" + num(m, m < 1 ? 1 : 0), ox - 50, p0[1] + 4);
        ctx.setLineDash([2, 6]); line(ctx, [p0, xy(years, Math.log(m))], "rgba(52,49,46,.18)", 1); ctx.setLineDash([]);
      });
      for (var k = 0; k < shown; k++) line(ctx, paths[k].map(function (v, t) { return xy(t, v); }), "rgba(63,111,125,.16)", 1);
      line(ctx, avg.map(function (v, t) { return xy(t, v); }), red, 3);
      line(ctx, median.map(function (v, t) { return xy(t, v); }), blue, 3);
      var g = median[years] / years;
      label(ctx, tr("average return compounded: ", "retorno promedio compuesto: ") + pct(mu, 1) + tr(" a year", " anual"), 82, 40, red);
      label(ctx, tr("median investor: ", "inversor mediano: ") + pct(Math.exp(g) - 1, 1) + tr(" a year", " anual"), 82, 64, blue);
      label(ctx, tr("rule of thumb μ − σ²/2: ", "regla μ − σ²/2: ") + pct(mu - sigma * sigma / 2, 1), 82, 88, ink);
    }
    draw();
  }

  function buildKellyGrowth(mount) {
    var c = canvas(tr("Growth rate per round against the fraction of wealth bet on a coin that multiplies by 1.5 or 0.6, with sample wealth paths", "Tasa de crecimiento por ronda según la fracción de la riqueza apostada en una moneda que multiplica por 1,5 o 0,6, con trayectorias de riqueza de ejemplo"), 440);
    mount.appendChild(c);
    var ct = controls(mount);
    var frow = row(ct, "f", 0, 1, 0.01, 0.25, draw);
    var bar = buttonBar(ct);
    var seed = 5;
    button(bar, tr("New paths", "Nuevas trayectorias"), function () { seed += 17; draw(); });
    var ctx = context(c);
    function g(f) { return 0.5 * Math.log(1 + 0.5 * f) + 0.5 * Math.log(1 - 0.4 * f); }
    function draw() {
      var f = parseFloat(frow.input.value);
      frow.label.textContent = tr("fraction of wealth bet each round = ", "fracción de la riqueza apostada por ronda = ") + pct(f, 0);
      clear(ctx, c);
      // Top: growth rate against the fraction bet.
      var ox = 70, oy = 170, w = 560, h = 130, gmin = -0.06, gmax = 0.012;
      function cy(v) { return oy - (v - gmin) / (gmax - gmin) * h; }
      axes(ctx, ox, oy - h, w, h, tr("fraction bet", "fracción apostada"), "");
      ctx.setLineDash([5, 5]); line(ctx, [[ox, cy(0)], [ox + w, cy(0)]], muted, 1.1); ctx.setLineDash([]);
      var pts = [];
      for (var i = 0; i <= 100; i++) pts.push([ox + i / 100 * w, cy(g(i / 100))]);
      line(ctx, pts, ink, 2.5);
      var gx = g(f), mx = ox + f * w, my = cy(gx);
      ctx.fillStyle = gx >= 0 ? green : red;
      ctx.beginPath(); ctx.arc(mx, my, 6, 0, 2 * Math.PI); ctx.fill();
      ctx.fillStyle = muted; ctx.font = "13px Georgia, serif";
      ctx.fillText(tr("best: 25%", "óptimo: 25%"), ox + 0.25 * w - 30, cy(g(0.25)) - 10);
      ctx.fillText(tr("breakeven: 50%", "empate: 50%"), ox + 0.5 * w - 44, cy(0) + 18);
      label(ctx, tr("growth per round: ", "crecimiento por ronda: ") + pct(Math.exp(gx) - 1, 2), 82, 32, gx >= 0 ? green : red);
      // Bottom: twenty players, 100 rounds each, at the chosen fraction.
      var by = 410, bh = 170, rounds = 100, lo = Math.log(0.01), hi = Math.log(100);
      axes(ctx, ox, by - bh, w, bh, tr("rounds", "rondas"), tr("wealth (log)", "riqueza (log)"));
      function py(v) { return by - (Math.max(lo, Math.min(hi, v)) - lo) / (hi - lo) * bh; }
      ctx.setLineDash([5, 5]); line(ctx, [[ox, py(0)], [ox + w, py(0)]], muted, 1.1); ctx.setLineDash([]);
      var rng = seeded(seed), ends = [];
      for (var p = 0; p < 20; p++) {
        var v = 0, path = [[ox, py(0)]];
        for (var t = 1; t <= rounds; t++) {
          v += Math.log(rng.u() < 0.5 ? 1 + 0.5 * f : 1 - 0.4 * f);
          path.push([ox + t / rounds * w, py(v)]);
        }
        ends.push(v);
        line(ctx, path, v >= 0 ? "rgba(103,127,82,.45)" : "rgba(185,70,66,.45)", 1.3);
      }
      var ahead = ends.filter(function (e) { return e > 0; }).length;
      label(ctx, ahead + tr(" of 20 players ahead after 100 rounds", " de 20 jugadores arriba después de 100 rondas"), 82, by - bh - 10, ink);
    }
    draw();
  }

  function buildInsurance(mount) {
    var c = canvas(tr("Change in growth rate for a shipowner and an insurer as the insurance fee varies, with the band of fees where both gain", "Cambio en la tasa de crecimiento de un armador y de una aseguradora según la prima, con la franja de primas en la que ganan los dos"), 400);
    mount.appendChild(c);
    var ct = controls(mount);
    var wrow = row(ct, "W", 1.2, 30, 0.1, 10, draw);
    var ctx = context(c);
    var Fmin = 0.4, Fmax = 0.7;
    function owner(F) { return Math.log(2 - F) - 0.5 * Math.log(2); }
    function insurer(F, W) { return 0.5 * Math.log(W - 1 + F) + 0.5 * Math.log(W + F) - Math.log(W); }
    function draw() {
      var W = parseFloat(wrow.input.value);
      wrow.label.textContent = tr("insurer's wealth = ", "riqueza de la aseguradora = ") + num(W, 1) + tr(" (owner has 2, can lose 1)", " (el armador tiene 2 y puede perder 1)");
      clear(ctx, c);
      var ox = 70, oy = 330, w = 560, h = 260, ymin = -0.06, ymax = 0.06;
      function px(F) { return ox + (F - Fmin) / (Fmax - Fmin) * w; }
      function py(v) { return oy - (Math.max(ymin, Math.min(ymax, v)) - ymin) / (ymax - ymin) * h; }
      var lo = (-(2 * W - 1) + Math.sqrt((2 * W - 1) * (2 * W - 1) + 4 * W)) / 2, hi = 2 - Math.SQRT2;
      if (lo < hi) {
        ctx.fillStyle = "rgba(103,127,82,.16)";
        ctx.fillRect(px(lo), oy - h, px(hi) - px(lo), h);
        ctx.fillStyle = green; ctx.font = "14px Georgia, serif";
        ctx.fillText(tr("both grow faster", "los dos crecen más"), px(lo) + 4, oy - h + 18);
      }
      axes(ctx, ox, oy - h, w, h, tr("fee", "prima"), tr("change in growth", "cambio en crecimiento"));
      ctx.setLineDash([5, 5]); line(ctx, [[ox, py(0)], [ox + w, py(0)]], muted, 1.1);
      line(ctx, [[px(0.5), oy - h], [px(0.5), oy]], "rgba(52,49,46,.35)", 1); ctx.setLineDash([]);
      ctx.fillStyle = muted; ctx.font = "13px Georgia, serif";
      ctx.fillText(tr("expected loss 0.5", "pérdida esperada 0,5"), px(0.5) + 4, oy - 8);
      [0.4, 0.5, 0.6, 0.7].forEach(function (F) { ctx.fillText(num(F, 1), px(F) - 8, oy + 18); });
      var po = [], pi = [];
      for (var i = 0; i <= 120; i++) {
        var F = Fmin + (Fmax - Fmin) * i / 120;
        po.push([px(F), py(owner(F))]);
        pi.push([px(F), py(insurer(F, W))]);
      }
      line(ctx, po, blue, 3);
      line(ctx, pi, red, 3);
      label(ctx, tr("shipowner", "armador"), 82, 40, blue);
      label(ctx, tr("insurer", "aseguradora"), 82, 62, red);
      label(ctx, lo < hi ? tr("win-win fees: ", "primas donde ganan los dos: ") + num(lo, 3) + tr(" to ", " a ") + num(hi, 3) : tr("no fee helps both", "ninguna prima ayuda a los dos"), 330, 40, lo < hi ? green : ink);
    }
    draw();
  }

  var builders = {
    contraction: buildContraction,
    stability: buildStability,
    cobweb: buildCobweb,
    logistic: buildLogistic,
    feigenbaum: buildFeigenbaum,
    cantor: buildCantor,
    tent: buildTent,
    "power-law": buildPowerLaw,
    sampling: buildSampling,
    ergodicity: buildErgodicity,
    "small-divisors": buildSmallDivisors,
    "gauss-map": buildGaussMap,
    diagonal: buildDiagonal,
    lawvere: buildLawvere,
    recursive: buildRecursive,
    "branching-criticality": buildBranchingCriticality,
    "waddington-landscape": buildWaddingtonLandscape,
    "market-reflexivity": buildMarketReflexivity,
    "leverage-cascade": buildLeverageCascade,
    "volatility-clustering": buildVolatilityClustering,
    "volatility-drag": buildVolatilityDrag,
    "kelly-growth": buildKellyGrowth,
    insurance: buildInsurance
  };

  function initOne(mount) {
    if (mount.dataset.mounted) return;
    mount.dataset.mounted = "1";
    mount.innerHTML = "";
    var name = mount.dataset.sim;
    if (builders[name]) builders[name](mount);
  }

  function init() {
    var nodes = document.querySelectorAll(".fixed-point-sim");
    // Build each simulation only as it nears the viewport: building every
    // one on load blocked the main thread (750ms on an Explore page).
    if (!("IntersectionObserver" in window)) {
      for (var i = 0; i < nodes.length; i++) initOne(nodes[i]);
      return;
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        io.unobserve(e.target);
        initOne(e.target);
      });
    }, { rootMargin: "800px 0px" });
    for (var j = 0; j < nodes.length; j++) io.observe(nodes[j]);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
