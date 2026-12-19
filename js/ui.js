document.addEventListener('DOMContentLoaded', function() {
  var ES = document.documentElement.lang === 'es';
  function tr(en, es) { return ES ? es : en; }

  // Hamburger menu toggle (with Escape and outside-click close)
  var menuToggle = document.getElementById('menu-toggle');
  var menu = document.getElementById('menu');
  if (menuToggle && menu) {
    function closeMenu(returnFocus) {
      if (!menu.classList.contains('open')) return;
      menu.classList.remove('open');
      menuToggle.setAttribute('aria-expanded', 'false');
      if (returnFocus) menuToggle.focus();
    }

    menuToggle.addEventListener('click', function() {
      var expanded = menu.classList.toggle('open');
      menuToggle.setAttribute('aria-expanded', String(expanded));
    });
    menu.querySelectorAll('a').forEach(function(link) {
      link.addEventListener('click', function() { closeMenu(false); });
    });
    document.addEventListener('keydown', function(e) {
      if (e.key === 'Escape') closeMenu(true);
    });
    document.addEventListener('click', function(e) {
      if (menu.classList.contains('open') && !menu.contains(e.target)) {
        closeMenu(false);
      }
    });
  }

  // Keyboard shortcut: "/" or Cmd/Ctrl+K jumps to search
  document.addEventListener('keydown', function(e) {
    var tag = e.target && e.target.tagName;
    var isEditable = tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT' || (e.target && e.target.isContentEditable);
    var isSlash = e.key === '/' && !e.metaKey && !e.ctrlKey && !e.altKey && !isEditable;
    var isCmdK = (e.key === 'k' || e.key === 'K') && (e.metaKey || e.ctrlKey) && !e.altKey;
    if (!isSlash && !isCmdK) return;

    var searchInput = document.getElementById('search-input');
    if (searchInput) {
      e.preventDefault();
      searchInput.focus();
      searchInput.select();
    } else if (isCmdK || isSlash) {
      e.preventDefault();
      window.location.href = ES ? '/es/search/' : '/search/';
    }
  });

  // Timeline "Show all" button
  var showMoreBtn = document.querySelector('.timeline-show-more');
  if (showMoreBtn) {
    showMoreBtn.addEventListener('click', function() {
      var timeline = document.querySelector('.timeline');
      if (timeline) {
        timeline.classList.add('timeline--expanded');
      }
      this.style.display = 'none';
    });
  }

  // Newsletter form submission
  document.querySelectorAll('.newsletter-form').forEach(function(newsletterForm) {
    newsletterForm.addEventListener('submit', function() {
      var button = this.querySelector('button');
      if (button) {
        button.disabled = true;
        button.textContent = tr('Subscribing...', 'Suscribiendo...');
      }
    });
  });

  // Footnote back-references (handles multiple references to the same footnote cleanly)
  var seenBackIds = Object.create(null);
  document.querySelectorAll('.footnote-reference a').forEach(function(ref) {
    var href = ref.getAttribute('href');
    if (!href) return;
    var id = href.replace('#', '');
    var def = document.getElementById(id);
    if (!def) return;
    seenBackIds[id] = (seenBackIds[id] || 0) + 1;
    var backId = seenBackIds[id] === 1 ? 'back-' + id : 'back-' + id + '-' + seenBackIds[id];
    var wrapper = ref.closest('.footnote-reference');
    if (wrapper) wrapper.id = backId;
    var backLink = document.createElement('a');
    backLink.href = '#' + backId;
    backLink.className = 'footnote-back';
    backLink.setAttribute('aria-label', tr('Back to text', 'Volver al texto'));
    backLink.textContent = '\u00A0\u21A9';
    var lastP = def.querySelector('p:last-of-type');
    if (lastP) {
      lastP.appendChild(backLink);
    } else {
      def.appendChild(backLink);
    }
  });

  // Share bar: copy link button (with fallback when navigator.clipboard is unavailable)
  function copyText(text, onSuccess, onError) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(onSuccess).catch(function() {
        fallbackCopy(text, onSuccess, onError);
      });
    } else {
      fallbackCopy(text, onSuccess, onError);
    }
  }

  function fallbackCopy(text, onSuccess, onError) {
    var ta = document.createElement('textarea');
    ta.value = text;
    ta.style.position = 'fixed';
    ta.style.opacity = '0';
    document.body.appendChild(ta);
    ta.select();
    try {
      document.execCommand('copy');
      onSuccess();
    } catch (err) {
      onError();
    }
    document.body.removeChild(ta);
  }

  document.querySelectorAll('.share-copy').forEach(function(btn) {
    btn.addEventListener('click', function() {
      var url = this.getAttribute('data-url');
      copyText(
        url,
        function() {
          btn.textContent = tr('Copied!', '¡Copiado!');
          btn.setAttribute('data-copied', '');
          setTimeout(function() {
            btn.textContent = tr('Copy link', 'Copiar enlace');
            btn.removeAttribute('data-copied');
          }, 2000);
        },
        function() {
          btn.textContent = tr('Failed', 'Falló');
          setTimeout(function() { btn.textContent = tr('Copy link', 'Copiar enlace'); }, 2000);
        }
      );
    });
  });

  // Open <details class="lic-course"> when navigating to #materia-N
  function openCourseFromHash() {
    if (!location.hash) return;
    var id = decodeURIComponent(location.hash.slice(1));
    var el = id && document.getElementById(id);
    if (el && el.matches('details.lic-course')) {
      el.open = true;
      el.scrollIntoView();
    }
  }
  window.addEventListener('hashchange', openCourseFromHash);
  openCourseFromHash();

  // Reading rail: mark the contents entry for the section being read.
  // The current section is the last heading whose top has passed a third of
  // the way down the viewport.
  var links = Array.prototype.slice.call(
    document.querySelectorAll('.reading-rail .toc a[href*="#"]'));
  if (links.length === 0) return;

  var entries = links.map(function(link) {
    var id = decodeURIComponent(link.getAttribute('href').split('#')[1] || '');
    return { link: link, heading: document.getElementById(id) };
  }).filter(function(e) { return e.heading; });
  if (entries.length === 0) return;

  var current = null;
  var ticking = false;

  function update() {
    ticking = false;
    var line = window.innerHeight / 3;
    var next = null;
    for (var i = 0; i < entries.length; i++) {
      if (entries[i].heading.getBoundingClientRect().top <= line) next = entries[i];
    }
    if (next === current) return;
    if (current) current.link.removeAttribute('aria-current');
    if (next) next.link.setAttribute('aria-current', 'location');
    current = next;
  }

  window.addEventListener('scroll', function() {
    if (!ticking) { ticking = true; requestAnimationFrame(update); }
  }, { passive: true });
  window.addEventListener('resize', update, { passive: true });
  update();
});
