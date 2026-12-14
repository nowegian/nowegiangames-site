// Tap a screenshot to see it large; arrows/swipe/keys move between shots, Esc or tap outside closes.
(function () {
  var links = [].slice.call(document.querySelectorAll('.shots a'));
  if (!links.length || !window.HTMLDialogElement) return;
  var dlg = document.createElement('dialog'); dlg.className = 'lightbox';
  dlg.innerHTML = '<img alt=""><p></p><button class="close" aria-label="Close">×</button>' +
    '<button class="nav prev" aria-label="Previous">‹</button><button class="nav next" aria-label="Next">›</button>';
  document.body.appendChild(dlg);
  var img = dlg.querySelector('img'), cap = dlg.querySelector('p'), cur = 0, x0 = null;
  function show(i) { cur = (i + links.length) % links.length; var a = links[cur], t = a.querySelector('img').alt;
    img.src = a.href; img.alt = t; cap.textContent = t + '  ·  ' + (cur + 1) + ' / ' + links.length; }
  links.forEach(function (a, i) { a.addEventListener('click', function (e) { e.preventDefault(); show(i); dlg.showModal(); }); });
  dlg.querySelector('.close').onclick = function () { dlg.close(); };
  dlg.querySelector('.prev').onclick = function () { show(cur - 1); };
  dlg.querySelector('.next').onclick = function () { show(cur + 1); };
  dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
  dlg.addEventListener('keydown', function (e) { if (e.key === 'ArrowLeft') show(cur - 1); if (e.key === 'ArrowRight') show(cur + 1); });
  dlg.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
  dlg.addEventListener('touchend', function (e) { if (x0 === null) return; var dx = e.changedTouches[0].clientX - x0; x0 = null;
    if (Math.abs(dx) > 40) show(cur + (dx < 0 ? 1 : -1)); });
})();
