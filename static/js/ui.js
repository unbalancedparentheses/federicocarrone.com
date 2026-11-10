// Hamburger menu toggle
document.addEventListener('DOMContentLoaded', function() {
  var menuToggle = document.getElementById('menu-toggle');
  var menu = document.getElementById('menu');
  if (menuToggle && menu) {
    menuToggle.addEventListener('click', function() {
      var expanded = menu.classList.toggle('open');
      menuToggle.setAttribute('aria-expanded', expanded);
    });
    menu.querySelectorAll('a').forEach(function(link) {
      link.addEventListener('click', function() {
        menu.classList.remove('open');
        menuToggle.setAttribute('aria-expanded', 'false');
      });
    });
  }
});

// Timeline "Show all" button
document.addEventListener('DOMContentLoaded', function() {
  var ES = document.documentElement.lang === 'es';
  function tr(en, es) { return ES ? es : en; }

  const showMoreBtn = document.querySelector('.timeline-show-more');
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
  const newsletterForm = document.querySelector('.newsletter-form');
  if (newsletterForm) {
    newsletterForm.addEventListener('submit', function() {
      const button = this.querySelector('button');
      button.disabled = true;
      button.textContent = tr('Subscribing...', 'Suscribiendo...');
    });
  }

  // Add lazy loading to gallery images
  document.querySelectorAll('.screens-gallery img, .reading-gallery img').forEach(function(img) {
    img.loading = 'lazy';
  });

  // Footnote back-references
  document.querySelectorAll('.footnote-reference a').forEach(function(ref) {
    var href = ref.getAttribute('href');
    if (!href) return;
    var id = href.replace('#', '');
    var def = document.getElementById(id);
    if (!def) return;
    // Give the reference an id so we can link back
    var backId = 'back-' + id;
    ref.closest('.footnote-reference').id = backId;
    // Add back-arrow to the footnote definition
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

  // Share bar: copy link button
  document.querySelectorAll('.share-copy').forEach(function(btn) {
    btn.addEventListener('click', function() {
      var url = this.getAttribute('data-url');
      navigator.clipboard.writeText(url).then(function() {
        btn.textContent = tr('Copied!', '¡Copiado!');
        btn.setAttribute('data-copied', '');
        setTimeout(function() {
          btn.textContent = tr('Copy link', 'Copiar enlace');
          btn.removeAttribute('data-copied');
        }, 2000);
      }).catch(function() {
        btn.textContent = tr('Failed', 'Falló');
        setTimeout(function() { btn.textContent = tr('Copy link', 'Copiar enlace'); }, 2000);
      });
    });
  });
});

// Reading rail: mark the contents entry for the section being read.
// The current section is the last heading whose top has passed a third of
// the way down the viewport.
document.addEventListener('DOMContentLoaded', function() {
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
