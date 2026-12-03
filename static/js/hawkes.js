// Interactive Hawkes branching process: each event spawns Poisson(n) offspring,
// so one spark makes a family of average size 1/(1-n). No dependencies.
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

  function poisson(lambda) {
    var L = Math.exp(-lambda), k = 0, p = 1;
    do { k++; p *= Math.random(); } while (p > L);
    return k - 1;
  }

  function build(mount) {
    if (mount.dataset.mounted) return;
    mount.dataset.mounted = "1";

    var canvas = document.createElement("canvas");
    canvas.width = 560;
    canvas.height = 230;
    canvas.className = "hawkes-canvas";
    canvas.setAttribute("role", "img");
    canvas.setAttribute("aria-label", tr("A timeline of events with a self-exciting intensity curve", "Una línea de tiempo de eventos con una curva de intensidad autoexcitada"));
    var ctx = canvas.getContext("2d");

    var controls = document.createElement("div");
    controls.className = "hawkes-controls";
    var row = document.createElement("label");
    row.className = "hawkes-row";
    var label = document.createElement("span");
    label.className = "hawkes-label";
    var slider = document.createElement("input");
    slider.type = "range";
    slider.min = "0";
    slider.max = "0.98";
    slider.step = "0.01";
    slider.value = "0.90";
    row.appendChild(label);
    row.appendChild(slider);
    controls.appendChild(row);

    var bar = document.createElement("div");
    bar.className = "hawkes-bar";
    var spark = document.createElement("button");
    spark.type = "button";
    spark.textContent = tr("New spark", "Nueva chispa");
    var readout = document.createElement("span");
    readout.className = "hawkes-readout";
    bar.appendChild(spark);
    bar.appendChild(readout);
    controls.appendChild(bar);

    mount.innerHTML = "";
    mount.appendChild(canvas);
    mount.appendChild(controls);

    var events = [];
    var family = 0;

    function simulate() {
      var n = parseFloat(slider.value);
      events = [{ t: 0, gen: 0 }];
      var parents = [{ t: 0, gen: 0 }];
      var maxGen = 7;
      for (var g = 1; g <= maxGen && parents.length; g++) {
        var next = [];
        for (var i = 0; i < parents.length; i++) {
          var kids = poisson(n);
          for (var k = 0; k < kids; k++) {
            var child = {
              t: parents[i].t + 0.05 + Math.random() * Math.exp(-0.45 * g),
              gen: g
            };
            if (child.t <= 1.0) {
              next.push(child);
              events.push(child);
            }
          }
        }
        parents = next;
      }
      events.sort(function (a, b) { return a.t - b.t; });
      family = events.length;
      render();
    }

    function render() {
      var n = parseFloat(slider.value);
      var avg = 1 / Math.max(0.001, 1 - n);
      label.textContent = tr("branching ratio n = ", "razón de ramificación n = ") + num(n, 2) +
        tr("   average family size 1/(1-n) = ", "   tamaño medio de familia 1/(1-n) = ") + num(avg, 1);
      readout.textContent = tr("this spark produced ", "esta chispa produjo ") + num(family, 0) + tr(" events", " eventos");

      ctx.clearRect(0, 0, canvas.width, canvas.height);
      ctx.fillStyle = "#f7f3ec";
      ctx.fillRect(0, 0, canvas.width, canvas.height);
      ctx.strokeStyle = "rgba(112,101,89,.35)";
      ctx.beginPath();
      ctx.moveTo(28, 170);
      ctx.lineTo(532, 170);
      ctx.stroke();

      for (var i = 0; i < events.length; i++) {
        var e = events[i];
        var x = 28 + e.t * 504;
        var y = 170 - Math.min(115, e.gen * 15 + 12);
        ctx.strokeStyle = e.gen === 0 ? "#af2a2b" : "#2b6cb0";
        ctx.lineWidth = 1 + Math.max(0, 4 - e.gen) * 0.25;
        ctx.beginPath();
        ctx.moveTo(x, 170);
        ctx.lineTo(x, y);
        ctx.stroke();
      }

      ctx.strokeStyle = "rgba(175,42,43,.75)";
      ctx.lineWidth = 2;
      ctx.beginPath();
      for (var j = 0; j <= 220; j++) {
        var t = j / 220;
        var intensity = 0.05;
        for (var k = 0; k < events.length; k++) {
          if (events[k].t <= t) intensity += n * Math.exp(-(t - events[k].t) * 16);
        }
        var px = 28 + t * 504;
        var py = 155 - Math.min(105, intensity * 38);
        if (j === 0) ctx.moveTo(px, py);
        else ctx.lineTo(px, py);
      }
      ctx.stroke();

      ctx.fillStyle = "rgba(51,51,51,.78)";
      ctx.font = "13px serif";
      ctx.fillText(tr("time", "tiempo"), 498, 196);
    }

    slider.addEventListener("input", render);
    spark.addEventListener("click", simulate);
    simulate();
  }

  function init() {
    var nodes = document.querySelectorAll(".hawkes-sim");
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
