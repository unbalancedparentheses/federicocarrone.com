(function() {
  var STORAGE_KEY = 'theme';
  var THEMES = [
    { id: 'default', label: 'Editorial', icon: '◐' },
    { id: 'ghost', label: 'Cypherpunk', icon: 'λ' }
  ];

  /* An explicit click is stored; absence of a stored value means "follow the OS". */
  function getStoredTheme() {
    try {
      return localStorage.getItem(STORAGE_KEY);
    } catch (e) {
      return null;
    }
  }

  function getSystemTheme() {
    if (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches) {
      return 'ghost';
    }
    return 'default';
  }

  function getActiveTheme() {
    return getStoredTheme() || getSystemTheme();
  }

  function setStoredTheme(theme) {
    try {
      localStorage.setItem(STORAGE_KEY, theme);
    } catch (e) {}
  }

  function getThemeIndex(themeId) {
    for (var i = 0; i < THEMES.length; i++) {
      if (THEMES[i].id === themeId) return i;
    }
    return 0;
  }

  function applyTheme(themeId) {
    if (themeId && themeId !== 'default') {
      document.documentElement.setAttribute('data-theme', themeId);
    } else {
      document.documentElement.removeAttribute('data-theme');
    }
    updateToggleButton(themeId);
  }

  function updateToggleButton(themeId) {
    var button = document.getElementById('theme-toggle');
    if (!button) return;

    var index = getThemeIndex(themeId);
    var nextIndex = (index + 1) % THEMES.length;
    var currentTheme = THEMES[index];
    var nextTheme = THEMES[nextIndex];

    button.textContent = currentTheme.icon;
    button.setAttribute('aria-label', 'Theme: ' + currentTheme.label + '. Click for ' + nextTheme.label);
    button.setAttribute('title', currentTheme.label);
  }

  function cycleTheme() {
    var index = getThemeIndex(getActiveTheme());
    var nextTheme = THEMES[(index + 1) % THEMES.length].id;

    setStoredTheme(nextTheme);
    applyTheme(nextTheme);
  }

  // Apply immediately to prevent flash
  applyTheme(getActiveTheme());

  // Track the OS for as long as the reader has not made an explicit choice.
  if (window.matchMedia) {
    var query = window.matchMedia('(prefers-color-scheme: dark)');
    var onSystemChange = function() {
      if (!getStoredTheme()) applyTheme(getSystemTheme());
    };
    if (query.addEventListener) {
      query.addEventListener('change', onSystemChange);
    } else if (query.addListener) {
      query.addListener(onSystemChange);
    }
  }

  document.addEventListener('DOMContentLoaded', function() {
    var button = document.getElementById('theme-toggle');
    if (button) {
      button.addEventListener('click', cycleTheme);
      updateToggleButton(getActiveTheme());
    }
  });
})();
