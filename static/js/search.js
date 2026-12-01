(function () {
  const input = document.getElementById("search-input");
  const results = document.getElementById("search-results");
  const status = document.getElementById("search-status");
  if (!input || !results || !status) return;

  const form = input.closest("form");
  if (form) {
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      search(input.value);
    });
  }

  // Each language has its own full-text index: /es/search/ searches Spanish pages.
  const es = document.documentElement.lang === "es";
  const indexUrl = es ? "/search-index.es.json" : "/search-index.en.json";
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
  let searchSeq = 0;

  // Lowercase and drop accents without changing string length so highlight
  // offsets in folded text align with the original text.
  function fold(s) {
    return s
      .replace(/[^\u0000-\u007f]/g, (c) => {
        const base = c.normalize("NFD")[0];
        return base.length === 1 ? base : c;
      })
      .toLowerCase();
  }

  function loadIndex() {
    if (docs) return Promise.resolve(docs);
    if (loading) return loading;
    status.textContent = t.loading;
    loading = fetch(indexUrl)
      .then((r) => {
        if (!r.ok) throw new Error("HTTP " + r.status);
        return r.json();
      })
      .then((list) => {
        docs = (Array.isArray(list) ? list : []).map((d) => ({
          path: d.p,
          title: d.t || "",
          description: d.d || "",
          body: d.b || "",
          section: d.s || "",
          date: d.dt || "",
          keywords: d.k || [],
          _t: fold(d.t || ""),
          _d: fold(d.d || ""),
          _k: fold((d.k || []).join(" ")),
          _b: fold(d.b || ""),
        }));
        if (status.textContent === t.loading) status.textContent = "";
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

  function highlight(text, terms) {
    const folded = fold(text);
    const marks = [];
    for (const ft of terms) {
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

  function snippet(body, foldedBody, terms, radius = 100) {
    if (!body) return "";
    let pos = -1;
    for (const ft of terms) {
      const p = foldedBody.indexOf(ft);
      if (p !== -1 && (pos === -1 || p < pos)) pos = p;
    }
    if (pos === -1) return escapeHtml(body.slice(0, radius * 2)) + (body.length > radius * 2 ? "…" : "");
    let start = Math.max(0, pos - radius);
    let end = Math.min(body.length, pos + radius);
    // Snap to word boundaries when possible.
    if (start > 0) {
      const sp = body.indexOf(" ", start);
      if (sp !== -1 && sp < pos) start = sp + 1;
    }
    if (end < body.length) {
      const sp = body.lastIndexOf(" ", end);
      if (sp > pos) end = sp;
    }
    const chunk = (start > 0 ? "…" : "") + body.slice(start, end) + (end < body.length ? "…" : "");
    return highlight(chunk, terms);
  }

  function countHits(haystack, needle, cap) {
    let n = 0;
    let i = haystack.indexOf(needle);
    while (i !== -1 && n < cap) {
      n++;
      i = haystack.indexOf(needle, i + needle.length);
    }
    return n;
  }

  function score(doc, terms, phrase) {
    let matched = 0;
    let s = 0;
    for (const tl of terms) {
      let termScore = 0;
      if (doc._t.includes(tl)) termScore += 14;
      if (doc._k.includes(tl)) termScore += 8;
      if (doc._d.includes(tl)) termScore += 5;
      const bodyHits = countHits(doc._b, tl, 5);
      if (bodyHits > 0) termScore += 1 + Math.min(bodyHits, 5) * 0.6;
      if (termScore > 0) {
        matched++;
        s += termScore;
      }
    }
    if (matched === 0) return 0;
    // Prefer results containing every query term above partial matches.
    if (terms.length > 1 && matched === terms.length) {
      s += 40;
      if (doc._t.includes(phrase)) s += 20;
      else if (doc._d.includes(phrase) || doc._b.includes(phrase)) s += 10;
    }
    return s;
  }

  function syncUrl(query) {
    const trimmed = query.trim();
    const url = trimmed ? location.pathname + "?q=" + encodeURIComponent(trimmed) : location.pathname;
    history.replaceState(null, "", url);
  }

  function search(query) {
    const seq = ++searchSeq;
    syncUrl(query);
    const rawTerms = query.trim().split(/\s+/).filter(Boolean);
    const terms = rawTerms.map(fold).filter(Boolean);
    if (!terms.length) {
      results.innerHTML = "";
      status.textContent = "";
      return;
    }
    const phrase = terms.join(" ");
    loadIndex()
      .then((all) => {
        if (seq !== searchSeq) return;
        const hits = all
          .map((d) => ({ doc: d, s: score(d, terms, phrase) }))
          .filter((h) => h.s > 0)
          .sort((a, b) => b.s - a.s)
          .slice(0, 30);

        if (!hits.length) {
          results.innerHTML = "";
          status.textContent = t.none(query.trim());
          return;
        }
        status.textContent = t.count(hits.length);
        results.innerHTML = hits
          .map(({ doc }) => {
            const title = highlight(doc.title, terms);
            const metaParts = [];
            if (doc.section) metaParts.push(escapeHtml(doc.section));
            if (doc.date) metaParts.push(escapeHtml(doc.date));
            const meta = metaParts.length
              ? '<span class="search-result-meta">' + metaParts.join(" · ") + "</span>"
              : "";
            const sn = doc.body
              ? snippet(doc.body, doc._b, terms)
              : snippet(doc.description, doc._d, terms);
            return (
              '<li><a class="search-result" href="' +
              escapeHtml(doc.path) +
              '">' +
              meta +
              '<span class="search-result-title">' +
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

  // Warm the index immediately so the first keystroke is instant.
  loadIndex().catch(() => {});

  const params = new URLSearchParams(window.location.search);
  const initial = params.get("q");
  if (initial) {
    input.value = initial;
    search(initial);
  }
})();
