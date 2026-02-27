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
      button.textContent = 'Subscribing...';
    });
  }

  // Add lazy loading to gallery images
  document.querySelectorAll('.watching-gallery img, .reading-gallery img').forEach(function(img) {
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
    backLink.setAttribute('aria-label', 'Back to text');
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
        btn.textContent = 'Copied!';
        btn.setAttribute('data-copied', '');
        setTimeout(function() {
          btn.textContent = 'Copy link';
          btn.removeAttribute('data-copied');
        }, 2000);
      }).catch(function() {
        btn.textContent = 'Failed';
        setTimeout(function() { btn.textContent = 'Copy link'; }, 2000);
      });
    });
  });
});
