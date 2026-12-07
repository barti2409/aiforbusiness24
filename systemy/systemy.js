/* Systemy: menu, wjeżdżanie sekcji, „żywy” kanał zdarzeń w hero, stos okien na stronie zbiorczej
   i tryb sesji zdjęciowej (?sesja: bez czatu i banera, strzałki ← → przełączają strony). */
(function () {
  var nav = document.getElementById('nav');
  addEventListener('scroll', function () { nav.classList.toggle('scroll', scrollY > 10); }, { passive: true });
  var burger = document.getElementById('burger');
  burger.addEventListener('click', function () { var o = nav.classList.toggle('otwarte'); burger.setAttribute('aria-expanded', o); });

  var io = new IntersectionObserver(function (w) { w.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('on'); io.unobserve(e.target); } }); }, { threshold: .12 });
  document.querySelectorAll('.rv').forEach(function (el) { io.observe(el); });

  // Kanał zdarzeń: co 2,6 s nowe zdarzenie na górze, zawsze 4 widoczne
  var feed = document.getElementById('feed'), dane = document.getElementById('zdarzenia');
  if (feed && dane) {
    var lista = JSON.parse(dane.textContent), i = 0, ILE = 4;
    var dodaj = function () {
      var z = lista[i++ % lista.length], el = document.createElement('div');
      el.className = 'zd';
      el.innerHTML = '<span class="ik' + (z.ak ? ' ak' : '') + '">' + z.ik + '</span><div><small><span>' + z.k + '</span><span>' + z.t + '</span></small><p>' + z.p + '</p></div>';
      feed.prepend(el);
      while (feed.children.length > ILE) feed.lastElementChild.remove();
    };
    for (var n = 0; n < ILE; n++) dodaj();
    setInterval(dodaj, 2600);
  }

  // Stos okien na /systemy/: co 3,2 s przód idzie na tył
  var okna = document.querySelectorAll('.stos .ekran');
  if (okna.length) setInterval(function () { okna.forEach(function (o) { o.dataset.p = (+o.dataset.p + 2) % 3; }); }, 3200);

  // Tryb sesji
  var STRONY = ['/systemy/', '/systemy/apartamenty/', '/systemy/wellness/', '/systemy/salony/'];
  var sesja = /[?&]sesja\b/.test(location.search);
  if (sesja) {
    document.documentElement.classList.add('sesja');
    var tu = STRONY.indexOf(location.pathname), pasek = document.createElement('div');
    pasek.className = 'sesja-pasek';
    pasek.innerHTML = STRONY.map(function (s, k) { return '<a href="' + s + '?sesja" class="' + (k === tu ? 'on' : '') + '"></a>'; }).join('');
    document.body.appendChild(pasek);
    addEventListener('keydown', function (e) {
      if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
      var k = (Math.max(tu, 0) + (e.key === 'ArrowRight' ? 1 : STRONY.length - 1)) % STRONY.length;
      location.href = STRONY[k] + '?sesja';
    });
    // linki wewnątrz /systemy/ zachowują tryb sesji
    document.querySelectorAll('a[href^="/systemy/"]').forEach(function (a) { if (a.getAttribute('href').indexOf('?') < 0) a.href = a.getAttribute('href') + '?sesja'; });
  }
})();
