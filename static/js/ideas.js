// Ideas page: hovering or focusing an idea lights it and its neighbours and
// shows its pieces in the side panel; clicking pins it until another click.
(function () {
  const svg = document.querySelector(".ideas-svg");
  if (!svg) return;
  const panels = document.querySelectorAll(".ideas-panel");
  const lines = svg.querySelectorAll(".ideas-links line");
  let pinned = null;

  function show(id) {
    svg.classList.toggle("is-focused", !!id);
    const near = new Set(id ? [id] : []);
    lines.forEach((l) => {
      const on = !!id && (l.dataset.a === id || l.dataset.b === id);
      l.classList.toggle("is-on", on);
      if (on) { near.add(l.dataset.a); near.add(l.dataset.b); }
    });
    // #idea=ergodicity opens the page with that idea pinned, so ideas can be linked.
  function fromHash() {
    const m = location.hash.match(/^#idea=([\w-]+)$/);
    if (m && svg.querySelector('.ideas-node[data-idea="' + m[1] + '"]')) {
      pinned = m[1];
      show(pinned);
      const part = document.getElementById("ideas");
      if (part) part.scrollIntoView();
    }
  }

  svg.querySelectorAll(".ideas-node").forEach((n) => {
      n.classList.toggle("is-near", near.has(n.dataset.idea));
      n.classList.toggle("is-current", n.dataset.idea === id);
    });
    panels.forEach((p) => { p.hidden = p.dataset.idea !== id; });
  }

  // #idea=ergodicity opens the page with that idea pinned, so ideas can be linked.
  function fromHash() {
    const m = location.hash.match(/^#idea=([\w-]+)$/);
    if (m && svg.querySelector('.ideas-node[data-idea="' + m[1] + '"]')) {
      pinned = m[1];
      show(pinned);
      const part = document.getElementById("ideas");
      if (part) part.scrollIntoView();
    }
  }

  svg.querySelectorAll(".ideas-node").forEach((n) => {
    const id = n.dataset.idea;
    n.addEventListener("mouseenter", () => { if (!pinned) show(id); });
    n.addEventListener("mouseleave", () => { if (!pinned) show(null); });
    n.addEventListener("focus", () => { if (!pinned) show(id); });
    n.addEventListener("click", () => {
      pinned = pinned === id ? null : id;
      show(pinned || id);
      history.replaceState(null, "", pinned ? "#idea=" + pinned : location.pathname);
    });
    n.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); n.dispatchEvent(new Event("click")); }
    });
  });
  fromHash();
  window.addEventListener("hashchange", fromHash);
})();
