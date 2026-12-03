document.addEventListener('DOMContentLoaded', function() {
  var ES = document.documentElement.lang === 'es';
  function tr(en, es) { return ES ? es : en; }

  document.querySelectorAll('pre').forEach(function(pre) {
    var button = document.createElement('button');
    button.className = 'copy-button';
    button.textContent = tr('Copy', 'Copiar');
    button.setAttribute('aria-label', tr('Copy code to clipboard', 'Copiar el código al portapapeles'));

    function showSuccess() {
      button.textContent = tr('Copied!', '¡Copiado!');
      button.classList.add('copied');
      setTimeout(function() {
        button.textContent = tr('Copy', 'Copiar');
        button.classList.remove('copied');
      }, 2000);
    }

    function showError() {
      button.textContent = tr('Failed', 'Falló');
      button.classList.add('error');
      setTimeout(function() {
        button.textContent = tr('Copy', 'Copiar');
        button.classList.remove('error');
      }, 2000);
    }

    function fallbackCopy(text) {
      var textarea = document.createElement('textarea');
      textarea.value = text;
      textarea.style.position = 'fixed';
      textarea.style.opacity = '0';
      document.body.appendChild(textarea);
      textarea.select();
      try {
        document.execCommand('copy');
        showSuccess();
      } catch (err) {
        showError();
      }
      document.body.removeChild(textarea);
    }

    button.addEventListener('click', function() {
      var code = pre.querySelector('code');
      var text = code ? code.textContent : pre.textContent;

      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(showSuccess).catch(function() {
          fallbackCopy(text);
        });
      } else {
        fallbackCopy(text);
      }
    });

    pre.style.position = 'relative';
    pre.appendChild(button);
  });
});
