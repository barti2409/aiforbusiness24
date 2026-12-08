/* Personalizacja demo pod link z prospekcji (08.12.2026): ?dla=Nazwa firmy → plakietka „Przygotowane dla: …”
   nad nagłówkiem i nazwa w tytule karty. Tekst wstawiany przez textContent (bez HTML z adresu). */
(function () {
  var dla = new URLSearchParams(location.search).get("dla");
  if (!dla) return;
  dla = dla.trim().slice(0, 60);
  if (!dla) return;
  var h1 = document.querySelector("h1");
  if (!h1) return;
  var p = document.createElement("div");
  p.style.cssText = "display:inline-flex;align-items:center;gap:8px;margin:0 0 14px;padding:7px 14px;border-radius:99px;background:#111;color:#fff;font:600 13px/1.2 Inter,system-ui,sans-serif;box-shadow:0 6px 18px rgba(0,0,0,.15)";
  var kropka = document.createElement("span");
  kropka.style.cssText = "width:8px;height:8px;border-radius:8px;background:#30d158;flex:none";
  var t = document.createElement("span");
  t.textContent = "Przygotowane dla: " + dla;
  p.appendChild(kropka); p.appendChild(t);
  h1.parentNode.insertBefore(p, h1);
  document.title = dla + " · " + document.title;
})();
