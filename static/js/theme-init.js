(function() {
  var storedTheme = null;
  try {
    storedTheme = localStorage.getItem('theme');
  } catch (e) {}

  if (storedTheme && storedTheme !== 'default') {
    document.documentElement.setAttribute('data-theme', storedTheme);
  }
})();
