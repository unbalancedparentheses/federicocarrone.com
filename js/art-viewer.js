// Art page viewer: the grid shows small cards; clicking one opens the full
// image in a <dialog> with its caption. Arrow keys move between pieces,
// Escape or a click outside the image closes. Without JS each card is still
// a plain link to the full image.
document.addEventListener('DOMContentLoaded', function () {
  var links = Array.prototype.slice.call(document.querySelectorAll('.art-image'));
  if (!links.length || typeof HTMLDialogElement !== 'function') return;

  var ES = document.documentElement.lang === 'es';
  var dialog = document.createElement('dialog');
  dialog.className = 'art-viewer';
  dialog.setAttribute('aria-label', ES ? 'Imagen ampliada' : 'Enlarged image');
  dialog.innerHTML =
    '<button type="button" class="art-viewer-close" aria-label="' + (ES ? 'Cerrar' : 'Close') + '">×</button>' +
    '<button type="button" class="art-viewer-prev" aria-label="' + (ES ? 'Anterior' : 'Previous') + '">‹</button>' +
    '<figure><img alt=""><figcaption></figcaption></figure>' +
    '<button type="button" class="art-viewer-next" aria-label="' + (ES ? 'Siguiente' : 'Next') + '">›</button>';
  document.body.appendChild(dialog);

  var img = dialog.querySelector('img');
  var caption = dialog.querySelector('figcaption');
  var current = 0;

  function show(i) {
    current = (i + links.length) % links.length;
    var link = links[current];
    var thumb = link.querySelector('img');
    img.src = link.getAttribute('href');
    img.alt = thumb ? thumb.alt : '';
    var source = link.parentNode.querySelector('figcaption');
    caption.innerHTML = source ? source.innerHTML : '';
    var item = link.closest('li[id]');
    if (item) history.replaceState(null, '', '#' + item.id);
  }

  links.forEach(function (link, i) {
    link.addEventListener('click', function (e) {
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button !== 0) return;
      e.preventDefault();
      show(i);
      dialog.showModal();
    });
  });

  dialog.querySelector('.art-viewer-close').addEventListener('click', function () { dialog.close(); });
  dialog.querySelector('.art-viewer-prev').addEventListener('click', function () { show(current - 1); });
  dialog.querySelector('.art-viewer-next').addEventListener('click', function () { show(current + 1); });

  // A click on the backdrop (the dialog itself, outside its children) closes.
  dialog.addEventListener('click', function (e) { if (e.target === dialog) dialog.close(); });

  dialog.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowLeft') { e.preventDefault(); show(current - 1); }
    else if (e.key === 'ArrowRight') { e.preventDefault(); show(current + 1); }
  });

  dialog.addEventListener('close', function () {
    links[current].focus({ preventScroll: true });
  });
});
