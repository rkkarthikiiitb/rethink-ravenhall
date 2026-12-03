/* Rethink Ravenhall: small progressive enhancements. Site works fully without JS. */
(function () {
  document.documentElement.classList.add('js');
  // Collapsible nav on small screens
  var btn = document.querySelector('.nav-toggle');
  var nav = document.getElementById('site-nav');
  if (btn && nav) {
    btn.hidden = false;
    var mq = window.matchMedia('(max-width: 52rem)');
    var set = function (open) {
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      nav.setAttribute('data-collapsed', open ? 'false' : 'true');
    };
    set(!mq.matches);
    btn.addEventListener('click', function () { set(btn.getAttribute('aria-expanded') !== 'true'); });
    (mq.addEventListener ? mq.addEventListener('change', function (e) { set(!e.matches); }) : mq.addListener(function (e) { set(!e.matches); }));
  }
  // Share links: use the current page URL
  var here = encodeURIComponent(location.href.split('#')[0]);
  var title = encodeURIComponent(document.title);
  var map = {
    facebook: 'https://www.facebook.com/sharer/sharer.php?u=' + here,
    x: 'https://twitter.com/intent/tweet?text=' + title + '&url=' + here,
    whatsapp: 'https://wa.me/?text=' + title + '%20' + here,
    email: 'mailto:?subject=' + title + '&body=' + here
  };
  if (location.protocol.indexOf('http') === 0) {
    document.querySelectorAll('[data-share]').forEach(function (a) {
      var k = a.getAttribute('data-share'); if (map[k]) a.href = map[k];
      if (k !== 'email') { a.target = '_blank'; a.rel = 'noopener'; }
    });
  }
  // Copy link
  document.querySelectorAll('[data-copy-link]').forEach(function (b) {
    if (!navigator.clipboard) return;
    b.hidden = false;
    b.addEventListener('click', function () {
      navigator.clipboard.writeText(location.href.split('#')[0]).then(function () { b.textContent = 'Link copied'; });
    });
  });
  // Print button
  document.querySelectorAll('[data-print]').forEach(function (b) { b.hidden = false; b.addEventListener('click', function () { window.print(); }); });
  // Formspree AJAX submit (falls back to normal POST without JS)
  document.querySelectorAll('form[data-ajax]').forEach(function (f) {
    var status = f.querySelector('.form-status');
    f.addEventListener('submit', function (e) {
      if (f.action.indexOf('YOUR_FORM_ID') !== -1) {
        e.preventDefault();
        status.textContent = 'This form is not connected yet (placeholder form ID). Please check back soon.';
        return;
      }
      if (!window.fetch) return;
      e.preventDefault();
      status.textContent = 'Sending…';
      fetch(f.action, { method: 'POST', body: new FormData(f), headers: { 'Accept': 'application/json' } })
        .then(function (r) {
          if (r.ok) { f.reset(); status.textContent = 'Thank you, you are signed up. Please check your email.'; }
          else { status.textContent = 'Sorry, something went wrong. Please try again or email us.'; }
        })
        .catch(function () { status.textContent = 'Sorry, we could not send that. Please check your connection and try again.'; });
    });
  });

  // Photo gallery: simple lightbox using the native <dialog>. Without JS (or dialog support) the links just open the larger photo.
  var links = Array.prototype.slice.call(document.querySelectorAll('a[data-lightbox]'));
  if (links.length && typeof HTMLDialogElement === 'function') {
    var dlg = document.createElement('dialog');
    dlg.className = 'lightbox';
    dlg.setAttribute('aria-label', 'Photo viewer');
    dlg.innerHTML = '<figure><img alt="" width="1200" height="800"><figcaption></figcaption>' +
      '<div class="lb-actions"><button type="button" data-prev>Previous</button><button type="button" data-next>Next</button><button type="button" data-close>Close</button></div></figure>';
    document.body.appendChild(dlg);
    var big = dlg.querySelector('img'), cap = dlg.querySelector('figcaption'), cur = 0, opener = null;
    var show = function (i) {
      cur = (i + links.length) % links.length;
      var a = links[cur], im = a.querySelector('img'), fc = a.parentNode.querySelector('figcaption');
      big.src = a.href; big.alt = im ? im.alt : '';
      cap.textContent = (fc ? fc.textContent + ' ' : '') + 'Photo: Karthik, Mt Atkinson Advocacy Forum, Dec 2026. (' + (cur + 1) + ' of ' + links.length + ')';
    };
    links.forEach(function (a, i) {
      a.addEventListener('click', function (e) { e.preventDefault(); opener = a; show(i); dlg.showModal(); });
    });
    dlg.querySelector('[data-prev]').addEventListener('click', function () { show(cur - 1); });
    dlg.querySelector('[data-next]').addEventListener('click', function () { show(cur + 1); });
    dlg.querySelector('[data-close]').addEventListener('click', function () { dlg.close(); });
    dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
    dlg.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowLeft') show(cur - 1); else if (e.key === 'ArrowRight') show(cur + 1);
    });
    dlg.addEventListener('close', function () { if (opener) opener.focus(); });
  }
})();
