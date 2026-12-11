// Course map for the Licenciatura en Sistemas Complejos
// (templates/shortcodes/licenciatura_map.html). Picking a subject, from the
// <select> or by clicking its box, highlights its direct prerequisites and
// the subjects it directly unlocks, and writes them out in the detail line.
// The map can be zoomed and expanded into a full-screen dialog.
(() => {
  'use strict';

  const MIN_ZOOM = 0.35;
  const MAX_ZOOM = 1.5;
  const STEP = 0.15;

  function init(root) {
    const data = JSON.parse(root.querySelector('.map-data').textContent);
    const labels = JSON.parse(root.dataset.labels);
    const initial = root.dataset.initial;
    const width = Number(root.dataset.width);
    const height = Number(root.dataset.height);
    const byId = new Map(data.map((c) => [c.id, c]));
    const unlocksOf = new Map(data.map((c) => [c.id, []]));
    for (const c of data) for (const r of c.requires) unlocksOf.get(r)?.push(c.id);

    const select = root.querySelector('.map-select');
    const nodes = [...root.querySelectorAll('.map-node')];
    const edges = [...root.querySelectorAll('.map-edge')];
    const scroll = root.querySelector('.map-scroll');
    const canvas = root.querySelector('.map-canvas');
    const sizer = root.querySelector('.map-size');
    const zoomOut = root.querySelector('.map-zoom');
    const detail = root.querySelector('.map-detail');
    const defaultZoom = () => (scroll.clientWidth < 600 ? 0.5 : 0.7);

    let zoom = defaultZoom();
    let selected = '';
    let dialog = null;

    function size() {
      canvas.style.transform = `scale(${zoom})`;
      sizer.style.width = `${width * zoom}px`;
      sizer.style.height = `${height * zoom}px`;
      zoomOut.textContent = `${Math.round(zoom * 100)}%`;
    }

    function centre(id) {
      const n = nodes.find((x) => x.dataset.course === id);
      if (!n) return;
      const x = (n.offsetLeft + n.offsetWidth / 2) * zoom;
      const y = (n.offsetTop + n.offsetHeight / 2) * zoom;
      scroll.scrollTo({
        left: Math.max(0, x - scroll.clientWidth / 2),
        top: Math.max(0, y - scroll.clientHeight / 2),
      });
    }

    function describe(item, before, after) {
      detail.replaceChildren();
      if (!item) {
        detail.textContent = initial;
        return;
      }
      const head = document.createElement('strong');
      head.textContent = `${item.id} · ${item.name}`;
      detail.append(head);
      for (const [label, ids] of [[labels.req, before], [labels.next, after]]) {
        const p = document.createElement('p');
        const names = [...ids].map((k) => `${k} · ${byId.get(k).name}`).join('; ');
        p.textContent = `${label}: ${names || labels.none}`;
        detail.append(p);
      }
    }

    function pick(id, scrollTo = false) {
      selected = id;
      select.value = id;
      const item = byId.get(id);
      const before = new Set(item ? item.requires : []);
      const after = new Set(item ? unlocksOf.get(id) : []);
      root.classList.toggle('has-selection', Boolean(item));
      for (const n of nodes) {
        const key = n.dataset.course;
        n.classList.toggle('selected', key === id);
        n.classList.toggle('prereq', before.has(key));
        n.classList.toggle('unlocks', after.has(key));
        n.classList.toggle('dimmed', Boolean(item) && key !== id && !before.has(key) && !after.has(key));
        n.setAttribute('aria-pressed', String(key === id));
      }
      for (const e of edges) {
        const incoming = Boolean(item) && e.dataset.to === id;
        const outgoing = Boolean(item) && e.dataset.from === id;
        e.classList.toggle('prereq', incoming);
        e.classList.toggle('unlocks', outgoing);
        e.classList.toggle('dimmed', Boolean(item) && !incoming && !outgoing);
        // Paint highlighted edges last so they sit on top of the rest.
        if (incoming || outgoing) e.parentElement.appendChild(e);
      }
      describe(item, before, after);
      if (item && scrollTo) centre(id);
    }

    function setZoom(next) {
      const old = zoom;
      zoom = Math.max(MIN_ZOOM, Math.min(MAX_ZOOM, next));
      const x = (scroll.scrollLeft + scroll.clientWidth / 2) / old;
      const y = (scroll.scrollTop + scroll.clientHeight / 2) / old;
      size();
      scroll.scrollTo(x * zoom - scroll.clientWidth / 2, y * zoom - scroll.clientHeight / 2);
    }

    function expand(button) {
      if (dialog) {
        dialog.close();
        return;
      }
      const placeholder = document.createElement('div');
      root.before(placeholder);
      dialog = document.createElement('dialog');
      // The dialog lives on <body>, which is the dark ground; `paper`
      // gives it the reading surface's tokens.
      dialog.className = 'map-dialog paper';
      dialog.setAttribute('aria-label', labels.title);
      document.body.append(dialog);
      dialog.append(root);
      button.textContent = labels.close;
      dialog.addEventListener('close', () => {
        placeholder.replaceWith(root);
        dialog.remove();
        dialog = null;
        button.textContent = labels.expand;
        button.focus();
      }, { once: true });
      dialog.showModal();
      if (selected) centre(selected);
      button.focus();
    }

    for (const n of nodes) {
      n.addEventListener('click', () => pick(selected === n.dataset.course ? '' : n.dataset.course));
    }
    select.addEventListener('change', () => pick(select.value, true));
    for (const b of root.querySelectorAll('[data-map-action]')) {
      b.addEventListener('click', () => {
        const action = b.dataset.mapAction;
        if (action === 'in') setZoom(zoom + STEP);
        else if (action === 'out') setZoom(zoom - STEP);
        else if (action === 'reset') {
          pick('');
          zoom = defaultZoom();
          size();
          scroll.scrollTo(0, 0);
        } else if (action === 'expand') expand(b);
      });
    }

    size();
    // A reload can keep the <select>'s old value; start from it.
    if (select.value) pick(select.value, true);
  }

  function start() {
    for (const root of document.querySelectorAll('.course-map')) init(root);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
