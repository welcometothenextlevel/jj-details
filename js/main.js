/* JJ Details: menu, gallery, lightbox, text-message quote form. No libraries. */
(function () {
  'use strict';

  /* ---------- Mobile menu ---------- */
  var menuBtn = document.querySelector('.menu-btn');
  var nav = document.getElementById('main-nav');
  function setMenu(open) {
    nav.classList.toggle('open', open);
    menuBtn.setAttribute('aria-expanded', String(open));
    menuBtn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    menuBtn.querySelector('use').setAttribute('href', open ? '#i-close' : '#i-menu');
  }
  if (menuBtn && nav) {
    menuBtn.addEventListener('click', function () { setMenu(!nav.classList.contains('open')); });
    nav.addEventListener('click', function (e) { if (e.target.closest('a')) setMenu(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && nav.classList.contains('open')) { setMenu(false); menuBtn.focus(); } });
    document.addEventListener('click', function (e) { if (nav.classList.contains('open') && !e.target.closest('.site-header')) setMenu(false); });
  }

  /* ---------- Gallery: show more ---------- */
  var moreBtn = document.getElementById('more-btn');
  if (moreBtn) {
    moreBtn.addEventListener('click', function () {
      var step = parseInt(moreBtn.getAttribute('data-step'), 10) || 24;
      var hidden = document.querySelectorAll('#gallery li[hidden]');
      for (var i = 0; i < hidden.length && i < step; i++) hidden[i].hidden = false;
      var left = hidden.length - Math.min(step, hidden.length);
      if (left <= 0) moreBtn.parentNode.hidden = true;
      else document.getElementById('more-count').textContent = '(' + left + ' more)';
    });
  }

  /* ---------- Lightbox ---------- */
  var lb = document.getElementById('lightbox');
  var lbImg = lb.querySelector('.lb-img');
  var lbCap = lb.querySelector('.lb-cap');
  var items = [];
  var index = 0;
  var lastFocus = null;

  function visibleItems() {
    return Array.prototype.filter.call(document.querySelectorAll('[data-lb]'), function (el) { return !el.closest('[hidden]'); });
  }
  function show(i) {
    index = (i + items.length) % items.length;
    var el = items[index];
    var thumb = el.querySelector('img');
    lbImg.src = el.getAttribute('data-full');
    lbImg.alt = thumb ? thumb.alt : '';
    lbCap.textContent = el.getAttribute('data-cap') + ' · ' + (index + 1) + ' of ' + items.length;
    // warm the next image
    var next = items[(index + 1) % items.length];
    if (next) { var pre = new Image(); pre.src = next.getAttribute('data-full'); }
  }
  function open(el) {
    items = visibleItems();
    lastFocus = el;
    lb.hidden = false;
    document.body.classList.add('lb-open');
    show(items.indexOf(el));
    lb.querySelector('.lb-close').focus();
  }
  function close() {
    lb.hidden = true;
    document.body.classList.remove('lb-open');
    lbImg.removeAttribute('src');
    if (lastFocus) lastFocus.focus();
  }
  document.addEventListener('click', function (e) {
    var el = e.target.closest('[data-lb]');
    if (el) { e.preventDefault(); open(el); }
  });
  lb.querySelector('.lb-close').addEventListener('click', close);
  lb.querySelector('.lb-prev').addEventListener('click', function () { show(index - 1); });
  lb.querySelector('.lb-next').addEventListener('click', function () { show(index + 1); });
  lb.addEventListener('click', function (e) { if (e.target === lb) close(); });
  document.addEventListener('keydown', function (e) {
    if (lb.hidden) return;
    if (e.key === 'Escape') close();
    else if (e.key === 'ArrowLeft') show(index - 1);
    else if (e.key === 'ArrowRight') show(index + 1);
    else if (e.key === 'Tab') {
      var f = lb.querySelectorAll('button');
      var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  });
  var touchX = null;
  lb.addEventListener('touchstart', function (e) { touchX = e.touches[0].clientX; }, { passive: true });
  lb.addEventListener('touchend', function (e) {
    if (touchX === null) return;
    var dx = e.changedTouches[0].clientX - touchX;
    if (Math.abs(dx) > 50) show(index + (dx < 0 ? 1 : -1));
    touchX = null;
  }, { passive: true });

  /* ---------- Quote form → SMS ---------- */
  var form = document.getElementById('quote-form');
  if (form) {
    var number = form.getAttribute('data-sms');
    var err = document.getElementById('q-error');
    var done = document.getElementById('q-done');
    var preview = document.getElementById('q-preview');
    var again = document.getElementById('q-sms-again');
    var copyBtn = document.getElementById('q-copy');
    var copyStatus = document.getElementById('q-copy-status');
    var dateInput = document.getElementById('q-date');

    // no past dates
    var t = new Date();
    dateInput.min = t.getFullYear() + '-' + String(t.getMonth() + 1).padStart(2, '0') + '-' + String(t.getDate()).padStart(2, '0');

    function niceDate(v) {
      if (!v) return '';
      var p = v.split('-');
      var d = new Date(+p[0], +p[1] - 1, +p[2]);
      return d.toLocaleDateString('en-US', { weekday: 'short', month: 'short', day: 'numeric', year: 'numeric' });
    }
    function smsHref(body) {
      // "?&body=" is read by both iOS and Android messaging apps
      return 'sms:' + number + '?&body=' + encodeURIComponent(body);
    }

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var f = form.elements;
      var required = ['name', 'phone', 'vehicle', 'service'];
      var missing = [];
      required.forEach(function (n) {
        var ok = f[n].value.trim() !== '';
        f[n].setAttribute('aria-invalid', ok ? 'false' : 'true');
        if (!ok) missing.push(f[n]);
      });
      if (missing.length) {
        err.textContent = 'Please fill in your name, phone, vehicle and service.';
        err.hidden = false;
        missing[0].focus();
        return;
      }
      err.hidden = true;

      var lines = [
        'Hi JJ Details, I would like a quote.',
        'Name: ' + f.name.value.trim(),
        'Phone: ' + f.phone.value.trim(),
        'Vehicle: ' + f.vehicle.value.trim(),
        'Service: ' + f.service.value
      ];
      if (f.date.value) lines.push('Preferred date: ' + niceDate(f.date.value));
      if (f.message.value.trim()) lines.push('Message: ' + f.message.value.trim());
      var body = lines.join('\n');

      preview.value = body;
      again.href = smsHref(body);
      done.hidden = false;
      copyStatus.textContent = '';
      window.location.href = smsHref(body);
    });

    copyBtn.addEventListener('click', function () {
      var text = preview.value;
      function fallback() {
        preview.focus();
        preview.select();
        var ok = false;
        try { ok = document.execCommand('copy'); } catch (x) { ok = false; }
        copyStatus.textContent = ok ? 'Copied. Paste it in a text to (209) 225-7382.' : 'Select the message above and copy it.';
      }
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(text).then(function () {
          copyStatus.textContent = 'Copied. Paste it in a text to (209) 225-7382.';
        }, fallback);
      } else {
        fallback();
      }
    });
  }
})();
