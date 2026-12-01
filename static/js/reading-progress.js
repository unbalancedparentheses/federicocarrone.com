document.addEventListener('DOMContentLoaded', function() {
  var progressBar = document.getElementById('reading-progress');
  if (!progressBar) return;

  // Only track actual reading pages, not card grids or listing previews.
  var article = document.querySelector('main > article.article, main > article.series-episode');
  if (!article) return;

  var ticking = false;

  function updateProgress() {
    var articleRect = article.getBoundingClientRect();
    var articleTop = articleRect.top + window.scrollY;
    var articleHeight = article.offsetHeight;
    var windowHeight = window.innerHeight;
    var scrollY = window.scrollY;

    var start = articleTop;
    var end = articleTop + articleHeight - windowHeight;

    if (end <= start) {
      progressBar.style.transform = 'scaleX(0)';
      return;
    }

    var progress = (scrollY - start) / (end - start);
    progress = Math.max(0, Math.min(1, progress));
    progressBar.style.transform = 'scaleX(' + progress + ')';
  }

  function onScroll() {
    if (!ticking) {
      requestAnimationFrame(function() {
        updateProgress();
        ticking = false;
      });
      ticking = true;
    }
  }

  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', updateProgress, { passive: true });
  updateProgress();

  // Save and restore scroll position for articles (skip when navigating to a #hash anchor).
  var path = window.location.pathname;
  var key = 'scroll:' + path;

  function readSaved() {
    try {
      return sessionStorage.getItem(key);
    } catch (e) {
      return null;
    }
  }

  function writeSaved() {
    try {
      sessionStorage.setItem(key, String(Math.round(window.scrollY)));
    } catch (e) {
      // Ignore storage quota or private-mode restrictions.
    }
  }

  if (!window.location.hash) {
    var saved = readSaved();
    if (saved) {
      var y = parseInt(saved, 10);
      if (!isNaN(y) && y > 0) {
        window.scrollTo(0, y);
      }
    }
  }

  var saveTimer = null;
  window.addEventListener('scroll', function() {
    if (saveTimer) clearTimeout(saveTimer);
    saveTimer = setTimeout(writeSaved, 200);
  }, { passive: true });
  window.addEventListener('pagehide', writeSaved);
});
