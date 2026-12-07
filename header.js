/* Tells the sticky header when it has left the top of the page, so it can
   tighten and cast a shadow over the content passing beneath it. Runs for
   every reader — the header sticks with or without this; only the shading
   depends on it. */
(function () {
    var header = document.querySelector('.site-header');
    if (!header || !('IntersectionObserver' in window)) return;

    var sentinel = document.createElement('div');
    sentinel.setAttribute('aria-hidden', 'true');
    sentinel.style.cssText = 'position:absolute;top:0;inset-inline-start:0;width:1px;height:1px;pointer-events:none;';
    document.body.insertBefore(sentinel, document.body.firstChild);

    new IntersectionObserver(function (entries) {
        header.classList.toggle('is-stuck', !entries[0].isIntersecting);
    }, { threshold: 0 }).observe(sentinel);
})();

/* The language menu is a plain <details>, so it opens and closes without any
   script. This only adds what a menu is expected to do on top: close on
   Escape, on a click elsewhere, and when focus leaves it. */
(function () {
    var menus = document.querySelectorAll('.lang-switch');
    if (!menus.length) return;
    function closeAll(except) {
        Array.prototype.forEach.call(menus, function (m) {
            if (m !== except) m.removeAttribute('open');
        });
    }
    document.addEventListener('click', function (e) {
        closeAll(e.target.closest ? e.target.closest('.lang-switch') : null);
    });
    document.addEventListener('keydown', function (e) {
        if (e.key !== 'Escape') return;
        Array.prototype.forEach.call(menus, function (m) {
            if (!m.open) return;
            m.removeAttribute('open');
            m.querySelector('summary').focus();
        });
    });
    Array.prototype.forEach.call(menus, function (m) {
        m.addEventListener('focusout', function (e) {
            if (e.relatedTarget && !m.contains(e.relatedTarget)) m.removeAttribute('open');
        });
    });
})();
