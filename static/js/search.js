(function () {
  const input = document.getElementById("search-input");
  const results = document.getElementById("search-results");
  const status = document.getElementById("search-status");
  if (!input || !results || !status) return;

  // Each language has its own index: /es/search/ searches the Spanish pages.
  const es = document.documentElement.lang === "es";
  const indexUrl = es ? "/search_index.es.json" : "/search_index.en.json";
  const t = es
    ? {
        loading: "Cargando el índice…",
        failed: "No se pudo cargar el índice de búsqueda: ",
        none: (q) => "No hay resultados para \u201C" + q + "\u201D.",
        count: (n) => n + (n === 1 ? " resultado." : " resultados."),
      }
    : {
        loading: "Loading index…",
        failed: "Failed to load search index: ",
        none: (q) => "No results for \u201C" + q + "\u201D.",
        count: (n) => n + " result" + (n === 1 ? "" : "s") + ".",
      };

  let docs = null;
  let loading = null;

  function loadIndex() {
    if (docs) return Promise.resolve(docs);
    if (loading) return loading;
    status.textContent = t.loading;
    loading = fetch(indexUrl)
      .then((r) => {
        if (!r.ok) throw new Error("HTTP " + r.status);
        return r.json();
      })
      .then((data) => {
        const store = (data && data.documentStore && data.documentStore.docs) || {};
        docs = Object.values(store).filter((d) => d && d.title && d.path && d.path !== "/search/" && d.path !== "/es/search/");
        status.textContent = "";
        return docs;
      })
      .catch((err) => {
        status.textContent = t.failed + err.message;
        loading = null;
        throw err;
      });
    return loading;
  }

  function escapeHtml(s) {
    return s.replace(/[&<>"']/g, (c) =>
      ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c])
    );
  }

  // Lowercase and drop accents without changing the string's length, so an
  // index found in the folded text is the same index in the original:
  // "pagina" finds "Página", "cafe" finds "café".
  function fold(s) {
    return s
      .replace(/[^\u0000-\u007f]/g, (c) => {
        const base = c.normalize("NFD")[0];
        return base.length === 1 ? base : c;
      })
      .toLowerCase();
  }

  function highlight(text, terms) {
    const folded = fold(text);
    const marks = [];
    for (const term of terms) {
      const ft = fold(term);
      if (!ft) continue;
      let i = folded.indexOf(ft);
      while (i !== -1) {
        marks.push([i, i + ft.length]);
        i = folded.indexOf(ft, i + ft.length);
      }
    }
    marks.sort((a, b) => a[0] - b[0]);
    let out = "";
    let pos = 0;
    for (const [start, end] of marks) {
      if (start < pos) continue;
      out += escapeHtml(text.slice(pos, start)) + "<mark>" + escapeHtml(text.slice(start, end)) + "</mark>";
      pos = end;
    }
    return out + escapeHtml(text.slice(pos));
  }

  function snippet(body, terms, radius = 90) {
    if (!body) return "";
    const lower = fold(body);
    let pos = -1;
    for (const t of terms) {
      const p = lower.indexOf(fold(t));
      if (p !== -1 && (pos === -1 || p < pos)) pos = p;
    }
    if (pos === -1) return escapeHtml(body.slice(0, radius * 2)) + "…";
    const start = Math.max(0, pos - radius);
    const end = Math.min(body.length, pos + radius);
    const chunk = (start > 0 ? "…" : "") + body.slice(start, end) + (end < body.length ? "…" : "");
    return highlight(chunk, terms);
  }

  function score(doc, terms) {
    const title = fold(doc.title);
    const desc = fold(doc.description || "");
    const body = fold(doc.body || "");
    let s = 0;
    for (const t of terms) {
      if (!t) continue;
      const tl = fold(t);
      if (title.includes(tl)) s += 10;
      if (desc.includes(tl)) s += 4;
      if (body.includes(tl)) s += 1;
    }
    return s;
  }

  function search(query) {
    const terms = query.trim().split(/\s+/).filter(Boolean);
    if (!terms.length) {
      results.innerHTML = "";
      status.textContent = "";
      return;
    }
    loadIndex()
      .then((all) => {
        const hits = all
          .map((d) => ({ doc: d, s: score(d, terms) }))
          .filter((h) => h.s > 0)
          .sort((a, b) => b.s - a.s)
          .slice(0, 30);

        if (!hits.length) {
          results.innerHTML = "";
          status.textContent = t.none(query);
          return;
        }
        status.textContent = t.count(hits.length);
        results.innerHTML = hits
          .map(({ doc }) => {
            const title = highlight(doc.title, terms);
            const sn = snippet(doc.body || doc.description || "", terms);
            return (
              '<li><a class="search-result" href="' +
              escapeHtml(doc.path) +
              '"><span class="search-result-title">' +
              title +
              "</span>" +
              (sn ? '<span class="search-result-snippet">' + sn + "</span>" : "") +
              "</a></li>"
            );
          })
          .join("");
      })
      .catch(() => {});
  }

  let timer = null;
  input.addEventListener("input", () => {
    clearTimeout(timer);
    const q = input.value;
    timer = setTimeout(() => search(q), 120);
  });

  const params = new URLSearchParams(window.location.search);
  const initial = params.get("q");
  if (initial) {
    input.value = initial;
    search(initial);
  }
})();
