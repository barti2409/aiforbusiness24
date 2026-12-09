/* Personalizacja demo pod link z prospekcji (08.12.2026).
   ?dla=Nazwa firmy → plakietka „Przygotowane dla: …” nad nagłówkiem i nazwa w tytule karty.
   ?o=<base64url JSON> → sekcja z PRAWDZIWĄ ofertą firmy (pakiety / usługi / apartamenty z ich strony, odczytane przez
   Analityka) z klikalną rezerwacją. Cały tekst z adresu wstawiany przez textContent (bez HTML z adresu). */
(function () {
  var q = new URLSearchParams(location.search);
  var dla = (q.get("dla") || "").trim().slice(0, 60);
  // ?r=<id firmy z panelu> → panel zapisuje „otworzył demo” i wysyła Bartkowi powiadomienie (09.12.2026).
  var r = q.get("r");
  if (r && /^[0-9a-f-]{36}$/i.test(r) && !/podglad|localhost/.test(location.host)) {
    try { fetch("https://panel.aiforbusiness24.com/api/demo/otwarcie?r=" + r, { mode: "no-cors", keepalive: true }).catch(function () {}); } catch (e) {}
  }
  var h1 = document.querySelector("h1");
  if (dla && h1) {
    var p = document.createElement("div");
    p.style.cssText = "display:inline-flex;align-items:center;gap:8px;margin:0 0 14px;padding:7px 14px;border-radius:99px;background:#111;color:#fff;font:600 13px/1.2 Inter,system-ui,sans-serif;box-shadow:0 6px 18px rgba(0,0,0,.15)";
    var kropka = document.createElement("span");
    kropka.style.cssText = "width:8px;height:8px;border-radius:8px;background:#30d158;flex:none";
    var t = document.createElement("span");
    t.textContent = "Przygotowane dla: " + dla;
    p.appendChild(kropka); p.appendChild(t);
    h1.parentNode.insertBefore(p, h1);
    document.title = dla + " · " + document.title;
  }

  var raw = q.get("o");
  if (!raw) return;
  var lista;
  try {
    var b = atob(raw.replace(/-/g, "+").replace(/_/g, "/"));
    var bytes = new Uint8Array(b.length); for (var i = 0; i < b.length; i++) bytes[i] = b.charCodeAt(i);
    lista = JSON.parse(new TextDecoder().decode(bytes));
  } catch (e) { return; }
  if (!Array.isArray(lista) || !lista.length) return;
  lista = lista.slice(0, 4).map(function (x) { return { n: String(x.n || "").slice(0, 70), c: String(x.c || "").slice(0, 30), d: String(x.d || "").slice(0, 120) }; }).filter(function (x) { return x.n; });
  if (!lista.length) return;

  var b = document.body.className, sciezka = location.pathname;
  var rodzaj = /ak-well|wellness/.test(b + sciezka) ? "well" : /ak-apart|apartamenty/.test(b + sciezka) ? "apart" : /ak-klinika|kliniki/.test(b + sciezka) ? "klinika" : /ak-sprzat|sprzatanie/.test(b + sciezka) ? "sprzat" : /ak-szkola|szkoly/.test(b + sciezka) ? "szkola" : /ak-warsztat|warsztaty/.test(b + sciezka) ? "warsztat" : /ak-remont|remonty/.test(b + sciezka) ? "remont" : /ak-catering|catering/.test(b + sciezka) ? "catering" : "salon";
  var T = {
    well: { h: "Wasze pakiety w systemie rezerwacji", btn: "Zarezerwuj pakiet", krok: "Wybierz termin przyjazdu", ok: "Pakiet zarezerwowany i opłacony online. Gość dostał potwierdzenie, a recepcja widzi pobyt i zabiegi w jednym kalendarzu." },
    salon: { h: "Wasze usługi w systemie", btn: "Umów wizytę", krok: "Wybierz dzień wizyty", ok: "Wizyta zapisana. Klientka dostała potwierdzenie i przypomnienie dzień wcześniej, a wizyta jest już w grafiku." },
    warsztat: { h: "Wasze usługi w systemie zleceń", btn: "Umów serwis", krok: "Wybierz dzień przyjęcia auta", ok: "Termin zarezerwowany. Klient dostał potwierdzenie, a gdy auto będzie gotowe, dostanie SMS." },
    remont: { h: "Wasze usługi w systemie wycen", btn: "Poproś o wycenę", krok: "Wybierz dzień oględzin", ok: "Oględziny umówione. Klient dostał potwierdzenie, a wycena trafi do niego tego samego dnia." },
    catering: { h: "Wasza oferta w systemie zamówień", btn: "Zamów", krok: "Wybierz datę eventu", ok: "Zamówienie przyjęte, zaliczka opłacona. Kuchnia i kierowca widzą je już w planie." },
    klinika: { h: "Wasze usługi w systemie zapisów", btn: "Zapisz się", krok: "Wybierz dzień wizyty", ok: "Wizyta zapisana. Pacjent dostał potwierdzenie i przypomnienie dzień wcześniej, a termin jest już w grafiku specjalisty." },
    sprzat: { h: "Wasze usługi w systemie zleceń", btn: "Zamów usługę", krok: "Wybierz dzień", ok: "Zlecenie przyjęte i przypisane do ekipy. Klient dostanie potwierdzenie, a po pracy zdjęcia i raport." },
    szkola: { h: "Wasze kursy w systemie zapisów", btn: "Zapisz się", krok: "Wybierz termin startu", ok: "Zapis przyjęty i opłacony. Kursant dostał potwierdzenie, a lektor widzi go już na liście grupy." },
    apart: { h: "Wasze apartamenty w systemie", btn: "Sprawdź termin", krok: "Wybierz datę przyjazdu", ok: "Rezerwacja przyjęta. Termin zablokował się w Booking i Airbnb, a ekipa sprzątająca dostała zadanie." }
  }[rodzaj];

  var el = function (tag, css, txt) { var e = document.createElement(tag); if (css) e.style.cssText = css; if (txt != null) e.textContent = txt; return e; };
  var ak = "var(--ak, #111)";
  var sek = el("section", "padding:56px 0 8px;font-family:Inter,system-ui,sans-serif");
  var wr = el("div", "max-width:1180px;margin:0 auto;padding:0 24px");
  wr.appendChild(el("div", "font-size:.74rem;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:" + ak, dla ? "Demo dla: " + dla : "Twoje demo"));
  wr.appendChild(el("h2", "font-size:clamp(1.8rem,4vw,2.6rem);font-weight:700;letter-spacing:-.03em;line-height:1.05;margin-top:10px", T.h));
  wr.appendChild(el("p", "color:#525252;margin-top:10px;max-width:640px", "Pozycje i ceny wzięliśmy z Waszej strony. Kliknij i zobacz, jak klient rezerwuje sam, bez telefonu i wiadomości."));
  var grid = el("div", "display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px;margin-top:22px");
  var dni = []; var d0 = new Date(); for (var k = 1; dni.length < 5; k++) { var d = new Date(d0.getTime() + k * 864e5); dni.push(d); }
  lista.forEach(function (x) {
    var k = el("div", "background:#fff;border:1px solid rgba(0,0,0,.08);border-radius:20px;padding:18px;box-shadow:0 14px 40px rgba(0,0,0,.05);display:flex;flex-direction:column;gap:8px");
    k.appendChild(el("div", "font-weight:700;font-size:1.05rem;line-height:1.25", x.n));
    if (x.d) k.appendChild(el("div", "color:#737373;font-size:.9rem;line-height:1.4", x.d));
    if (x.c) k.appendChild(el("div", "font-weight:700;font-size:1.15rem;color:" + ak, x.c));
    var dol = el("div", "margin-top:auto;padding-top:6px");
    var btn = el("button", "width:100%;height:44px;border:0;border-radius:99px;background:#111;color:#fff;font-weight:600;cursor:pointer", T.btn);
    btn.type = "button";
    btn.onclick = function () {
      dol.innerHTML = "";
      dol.appendChild(el("div", "font-size:.8rem;color:#737373;margin-bottom:6px", T.krok));
      var r = el("div", "display:flex;gap:6px;flex-wrap:wrap");
      dni.forEach(function (d) {
        var c = el("button", "flex:1;min-width:52px;padding:8px 4px;border-radius:12px;border:1px solid rgba(0,0,0,.12);background:#fff;cursor:pointer;font:600 12px Inter,system-ui,sans-serif", d.toLocaleDateString("pl-PL", { weekday: "short", day: "numeric" }));
        c.type = "button";
        c.onclick = function () {
          dol.innerHTML = "";
          var ok = el("div", "background:#eaf7ee;border-radius:14px;padding:12px;font-size:.88rem;line-height:1.4;color:#14532d");
          ok.appendChild(el("b", "display:block;margin-bottom:4px", "✓ " + x.n + ", " + d.toLocaleDateString("pl-PL", { weekday: "long", day: "numeric", month: "long" })));
          ok.appendChild(el("span", "", T.ok));
          dol.appendChild(ok);
        };
        r.appendChild(c);
      });
      dol.appendChild(r);
    };
    dol.appendChild(btn); k.appendChild(dol); grid.appendChild(k);
  });
  wr.appendChild(grid);
  wr.appendChild(el("p", "font-size:.8rem;color:#A3A3A3;margin-top:12px", "W prawdziwym systemie ustawiamy całą Waszą ofertę, ceny sezonowe i wolne terminy."));
  sek.appendChild(wr);
  var hero = document.querySelector("section.hero, header.hero");
  if (hero && hero.parentNode) hero.parentNode.insertBefore(sek, hero.nextSibling); else document.body.insertBefore(sek, document.body.firstChild);
})();
