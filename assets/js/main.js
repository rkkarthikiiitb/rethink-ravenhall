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
})();
