/**
 * Runs before first paint so the theme never flashes.
 *
 * An explicit choice always wins and is sticky. With no explicit choice we
 * follow the operating system: readers who keep their machine in light mode
 * get the editorial theme, and people sitting in a dark desktop get the
 * phosphor one without having to discover the toggle.
 */
(function() {
  var storedTheme = null;
  try {
    storedTheme = localStorage.getItem('theme');
  } catch (e) {}

  if (storedTheme) {
    if (storedTheme !== 'default') {
      document.documentElement.setAttribute('data-theme', storedTheme);
    }
    return;
  }

  if (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches) {
    document.documentElement.setAttribute('data-theme', 'ghost');
  }
})();
