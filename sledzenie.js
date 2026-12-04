/* Pixel Meta (zestaw danych 1668415305061931) z banerem zgody — aiforbusiness24.com (04.12.2026).
   Bez zgody nic nie jest wysyłane ani zapisywane. Zgoda w localStorage „ab24_zgoda” (tak/nie), ważna 12 miesięcy.
   window.sledz(nazwa, parametry, idZdarzenia) — zdarzenia Meta (Lead, Contact, Purchase…), id = deduplikacja z API konwersji.
   window.ab24Meta(id) — dane dla serwera (zgoda, fbp, fbc, id, url), żeby panel wysłał to samo zdarzenie przez CAPI.
   Ładowany na stronach reklam: /salony, /vouchery, /vouchery/dziekujemy. */
(() => {
  const PIXEL = "1668415305061931";
  const KLUCZ = "ab24_zgoda", WAZNA = 365 * 864e5;
  const czytaj = () => { try { const z = JSON.parse(localStorage.getItem(KLUCZ) || "null"); return z && Date.now() - z.t < WAZNA ? z.v : null; } catch (e) { return null; } };
  const kolejka = []; let wlaczone = false;

  function wlacz() {
    if (wlaczone) return; wlaczone = true;
    !function (f, b, e, v, n, t, s) { if (f.fbq) return; n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments) }; if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = "2.0"; n.queue = []; t = b.createElement(e); t.async = !0; t.src = v; s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s) }(window, document, "script", "https://connect.facebook.net/en_US/fbevents.js");
    fbq("init", PIXEL); fbq("track", "PageView");
    kolejka.splice(0).forEach((a) => wyslij(...a));
  }
  const STANDARD = ["Lead", "Contact", "Purchase", "ViewContent", "InitiateCheckout", "Schedule", "CompleteRegistration"];
  function wyslij(nazwa, p, id) {
    if (!window.fbq) return;
    fbq(STANDARD.includes(nazwa) ? "track" : "trackCustom", nazwa, p || {}, id ? { eventID: id } : undefined);
  }

  window.sledz = (nazwa, p, id) => { const z = czytaj(); if (z === "tak") { wlacz(); wyslij(nazwa, p, id); } else if (z === null) kolejka.push([nazwa, p, id]); };
  const ciastko = (n) => (document.cookie.match("(^|; )" + n + "=([^;]*)") || [])[2] || "";
  window.ab24Meta = (id) => {
    let fbc = ciastko("_fbc");
    const klik = new URLSearchParams(location.search).get("fbclid");
    if (!fbc && klik) fbc = "fb.1." + Date.now() + "." + klik;
    return { zgoda: czytaj() === "tak", id, fbp: ciastko("_fbp"), fbc, url: location.href.split("#")[0] };
  };
  window.ab24NoweId = () => (crypto.randomUUID ? crypto.randomUUID() : Date.now() + "-" + Math.random().toString(36).slice(2));

  function zapisz(v) {
    try { localStorage.setItem(KLUCZ, JSON.stringify({ v, t: Date.now() })); } catch (e) {}
    const b = document.getElementById("zgodaBaner"); if (b) b.remove();
    if (v === "tak") wlacz(); else kolejka.length = 0;
  }
  function baner() {
    const css = document.createElement("style");
    css.textContent = `#zgodaBaner{position:fixed;left:16px;right:16px;bottom:16px;z-index:9998;max-width:560px;margin:0 auto;background:#0a0a0a;color:#f5f5f5;border-radius:20px;padding:20px 22px;box-shadow:0 20px 50px rgba(0,0,0,.35);font:14px/1.5 Inter,system-ui,sans-serif}
#zgodaBaner b{display:block;font:700 15px 'Space Grotesk',Inter,sans-serif;margin-bottom:4px}#zgodaBaner a{color:#fff}
#zgodaBaner .p{display:flex;gap:10px;margin-top:14px;flex-wrap:wrap}#zgodaBaner button{flex:1;min-width:140px;border:0;border-radius:999px;padding:12px 16px;font:600 14px Inter,system-ui,sans-serif;cursor:pointer}
#zgodaBaner .t{background:#fff;color:#0a0a0a}#zgodaBaner .n{background:transparent;color:#f5f5f5;border:1px solid rgba(255,255,255,.35)}`;
    document.head.appendChild(css);
    const d = document.createElement("div"); d.id = "zgodaBaner"; d.setAttribute("role", "dialog"); d.setAttribute("aria-label", "Zgoda na pliki cookies");
    d.innerHTML = `<b>Pliki cookies</b>Używamy plików cookies Meta (Facebook, Instagram), żeby mierzyć skuteczność reklam i pokazywać Ci dopasowane treści. Możesz się nie zgodzić, strona działa tak samo. <a href="/polityka-prywatnosci/#cookies">Więcej</a>
<div class="p"><button class="n" type="button">Tylko niezbędne</button><button class="t" type="button">Akceptuję</button></div>`;
    d.querySelector(".t").onclick = () => zapisz("tak");
    d.querySelector(".n").onclick = () => zapisz("nie");
    document.body.appendChild(d);
  }
  window.ab24ZmienZgode = () => { try { localStorage.removeItem(KLUCZ); } catch (e) {} if (!document.getElementById("zgodaBaner")) baner(); };

  if (/graj|nagranie/.test(location.hash + location.search)) return; // nagrania ekranu do rolek bez banera
  const z = czytaj();
  if (z === "tak") wlacz();
  else if (z === null) (document.readyState === "loading" ? document.addEventListener("DOMContentLoaded", baner) : baner());
})();
