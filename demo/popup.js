/* Wyskakujący formularz „Chcę to u siebie” na stronach demo AI for Business 24 (03.12.2026, jak na twinsoferta.pl).
   Delikatny: pokazuje się raz na osobę (localStorage), po X s albo po przewinięciu 2 ekranów, albo od razu przez AB24Popup.otworz()
   (np. po zakończeniu rozmowy z agentem). Zgłoszenie idzie do panelu AB24 → /leady + mail. NIE dodawać na /vouchery (tam sprzedaż od razu). */
(function () {
  var API = "https://panel-ab24.vercel.app/api/strona/formularz", T0 = Date.now(), KLUCZ = "ab24_popup_";
  var cfg = { strona: location.pathname, tytul: "Chcesz to w swojej firmie?", opis: "Zostaw e-mail, odezwę się i pokażę, jak to wdrożyć u Ciebie. Bez zobowiązań.", firma: "Nazwa firmy", opoznienie: 25000, przewiniecie: 2.2 };
  var css = "#ab24p{position:fixed;inset:0;z-index:9999;display:none;align-items:center;justify-content:center;padding:16px;background:rgba(10,10,10,.55);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px)}#ab24p.on{display:flex;animation:ab24in .25s ease}" +
    "@keyframes ab24in{from{opacity:0}to{opacity:1}}#ab24p .b{position:relative;width:100%;max-width:440px;max-height:calc(100vh - 32px);overflow:auto;background:#fff;color:#0a0a0a;border-radius:26px;padding:28px 24px 22px;box-shadow:0 30px 80px rgba(0,0,0,.35);font:15px/1.45 Inter,-apple-system,'Segoe UI',sans-serif}" +
    "#ab24p .x{position:absolute;top:10px;right:12px;width:38px;height:38px;border:0;border-radius:38px;background:#f2f2f4;font-size:22px;line-height:1;cursor:pointer;color:#0a0a0a}" +
    "#ab24p .tag{display:inline-block;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#5e5ce6;background:#eeeeff;padding:5px 11px;border-radius:99px}" +
    "#ab24p h3{margin:12px 0 6px;font:700 24px/1.15 'Space Grotesk',Inter,sans-serif;letter-spacing:-.02em}#ab24p p.o{margin:0 0 16px;color:#525252}" +
    "#ab24p form{display:grid;gap:9px}#ab24p input[type=text],#ab24p input[type=tel],#ab24p input[type=email]{width:100%;font:15px Inter,sans-serif;padding:13px 14px;border-radius:12px;border:1px solid rgba(0,0,0,.16);background:#fff;color:#0a0a0a}" +
    "#ab24p input:focus{outline:2px solid #0a0a0a;outline-offset:1px}#ab24p .d{display:grid;grid-template-columns:1fr 1fr;gap:9px}@media(max-width:420px){#ab24p .d{grid-template-columns:1fr}}" +
    "#ab24p label.z{display:flex;gap:9px;align-items:flex-start;font-size:12.5px;color:#525252}#ab24p label.z input{width:18px;height:18px;margin-top:1px;flex:none;accent-color:#0a0a0a}" +
    "#ab24p button.s{border:0;border-radius:99px;padding:14px 18px;font:700 16px Inter,sans-serif;background:#0a0a0a;color:#fff;cursor:pointer}#ab24p button.s:disabled{opacity:.55}" +
    "#ab24p .e{color:#b91c1c;font-size:13px;display:none}#ab24p .ok{display:none;text-align:center;padding:18px 0 8px}#ab24p .ok b{display:block;font:700 22px 'Space Grotesk',Inter,sans-serif;margin-bottom:6px}";
  function zbuduj() {
    if (document.getElementById("ab24p")) return;
    var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);
    var d = document.createElement("div"); d.id = "ab24p"; d.setAttribute("role", "dialog"); d.setAttribute("aria-modal", "true"); d.setAttribute("aria-labelledby", "ab24p-t");
    d.innerHTML = '<div class="b"><button class="x" type="button" aria-label="Zamknij">×</button><span class="tag">AI for Business 24</span><h3 id="ab24p-t"></h3><p class="o"></p>' +
      '<form novalidate><input type="text" name="hp" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px;width:1px;height:1px;opacity:0">' +
      '<div class="d"><input type="text" name="imie" placeholder="Imię" autocomplete="given-name"><input type="email" name="email" placeholder="E-mail" autocomplete="email" required></div>' +
      '<input type="text" name="firma" placeholder=""><input type="tel" name="telefon" placeholder="Numer WhatsApp (opcjonalnie)" autocomplete="tel">' +
      '<label class="z"><input type="checkbox" name="zgoda"><span>Zgadzam się na kontakt od AI for Business 24 w sprawie oferty (telefon, WhatsApp, e-mail). Zgodę mogę wycofać w każdej chwili.</span></label>' +
      '<p class="e"></p><button class="s" type="submit">Wyślij, odezwę się</button></form><div class="ok"><b>Dzięki! 🙌</b>Odezwę się najszybciej, jak to możliwe, zwykle tego samego dnia.<br>Bartek, AI for Business 24</div></div>';
    document.body.appendChild(d);
    d.querySelector("h3").textContent = cfg.tytul; d.querySelector("p.o").textContent = cfg.opis; d.querySelector('[name=firma]').placeholder = cfg.firma;
    d.querySelector(".x").onclick = zamknij;
    d.addEventListener("click", function (e) { if (e.target === d) zamknij(); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && d.classList.contains("on")) zamknij(); });
    var f = d.querySelector("form"), err = d.querySelector(".e"), btn = d.querySelector("button.s");
    f.addEventListener("submit", async function (e) {
      e.preventDefault(); err.style.display = "none";
      var idL = window.ab24NoweId ? window.ab24NoweId() : "";
      var b = { imie: f.imie.value.trim(), telefon: f.telefon.value.trim(), email: f.email.value.trim(), firma: f.firma.value.trim(), zgoda: f.zgoda.checked, hp: f.hp.value, t: T0, strona: cfg.strona, meta: window.ab24Meta ? window.ab24Meta(idL) : undefined };
      var blad = !b.imie ? "Podaj imię." : !b.email ? "Podaj e-mail." : !/^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test(b.email) ? "Sprawdź adres e-mail." : !b.zgoda ? "Zaznacz zgodę na kontakt." : "";
      if (blad) { err.textContent = blad; err.style.display = "block"; return; }
      btn.disabled = true; btn.textContent = "Wysyłam…";
      try {
        var r = await fetch(API, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(b) });
        var j = await r.json().catch(function () { return {}; });
        if (!r.ok) throw new Error(j.blad || "");
        f.style.display = "none"; d.querySelector(".ok").style.display = "block"; zapamietaj();
        try { if (window.sledz) window.sledz("Lead", { content_name: cfg.strona }, idL); } catch (x) {} /* Pixel tylko przez /sledzenie.js (zgoda); CAPI wysyła panel z tym samym idL */
      } catch (x) { err.textContent = x.message || "Nie udało się wysłać. Napisz na bartek@aiforbusiness24.com."; err.style.display = "block"; btn.disabled = false; btn.textContent = "Wyślij, odezwę się"; }
    });
  }
  function zapamietaj() { try { localStorage.setItem(KLUCZ + cfg.strona, "1"); } catch (e) {} }
  function bylo() { try { return !!localStorage.getItem(KLUCZ + cfg.strona); } catch (e) { return false; } }
  function otworz() { zbuduj(); document.getElementById("ab24p").classList.add("on"); }
  function zamknij() { var d = document.getElementById("ab24p"); if (d) d.classList.remove("on"); zapamietaj(); }
  var pokazane = false;
  function sam() { if (pokazane || bylo() || (window.AB24Popup && window.AB24Popup.wstrzymaj)) return; pokazane = true; otworz(); }
  window.AB24Popup = {
    init: function (c) { for (var k in c) cfg[k] = c[k]; if (/graj|nagranie/.test(location.hash + location.search)) return; /* nagrania ekranu do rolek bez okienka */ setTimeout(sam, cfg.opoznienie); addEventListener("scroll", function () { if (scrollY > innerHeight * cfg.przewiniecie) sam(); }, { passive: true }); },
    otworz: otworz, /* ręcznie, np. z przycisku „Chcę to u siebie” */
    poRozmowie: function () { if (!bylo()) setTimeout(otworz, 1500); }, /* po zakończeniu rozmowy z agentem — najlepszy moment */
    wstrzymaj: false, /* true w trakcie rozmowy, żeby okienko nie przeszkadzało */
  };
})();
