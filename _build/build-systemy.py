#!/usr/bin/env python3
"""Generuje /systemy/ i podstrony branżowe (07.12.2026). Uruchom: python3 _build/build-systemy.py
Treść jest tutaj, wygląd w /systemy/systemy.css, zachowanie w /systemy/systemy.js (podbij ?v= przy zmianach).
Bez nazw prawdziwych firm: na ekranach tylko przykładowe dane."""
import json, os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = 4
LOGO = '<svg class="logo-znak" viewBox="0 0 512 512" aria-hidden="true"><rect width="512" height="512" rx="116" fill="#0a0a0a"/><circle cx="203" cy="296" r="76" fill="none" stroke="#fff" stroke-width="42"/><rect x="258" y="220" width="42" height="152" rx="21" fill="#fff"/><rect x="336" y="232" width="42" height="140" rx="21" fill="#fff"/><path d="M357 118 C 360.5 149, 374 162.5, 405 166 C 374 169.5, 360.5 183, 357 214 C 353.5 183, 340 169.5, 309 166 C 340 162.5, 353.5 149, 357 118 Z" fill="#fff"/></svg>'

MENU = [("/#jak", "Jak to działa"), ("/systemy/", "Systemy"), ("/agenci/", "Agenci AI"), ("/cennik/", "Cennik"), ("/blog/", "Blog")]

BRANZE = {
  "apartamenty": dict(
    ak="ak-apart", branza="Najem krótkoterminowy", tytul_krotki="Apartamenty",
    title="System do zarządzania apartamentami na wynajem | AI for Business 24",
    opis="Jeden panel do zarządzania dziesiątkami apartamentów: Booking.com i Airbnb w jednym kalendarzu, sprzątanie, check-iny, rozliczenia z właścicielami i asystent AI.",
    odznaka="System dla firm zarządzających najmem",
    h1='100+ mieszkań.<br><span class="shine">Jeden panel.</span>',
    lead="Booking.com, Airbnb, sprzątanie, check-iny i rozliczenia z właścicielami w jednym miejscu. Zespół wie, co robić, a Ty widzisz cały biznes na jednym ekranie.",
    ekran="Panel najmu · dziś",
    kpi=[("Obłożenie", "87%", "+6%"), ("Przyjazdy", "14", ""), ("Grudzień", "1,9 mln THB", "")],
    zdarzenia=[
      dict(ik="🏠", ak=True, k="Airbnb · nowa rezerwacja", t="teraz", p="Ocean View 2B · 5 nocy · <em>38 400 THB</em>"),
      dict(ik="🧹", k="Sprzątanie zakończone", t="10:42", p="Villa Sunset 7 · zdjęcia i lista kontrolna ✓"),
      dict(ik="🔑", ak=True, k="Check-in", t="15:00", p="Kod do drzwi wysłany gościowi automatycznie"),
      dict(ik="📊", k="Rozliczenie właściciela", t="09:00", p="Raport za listopad wysłany do <em>23 właścicieli</em>"),
      dict(ik="📅", ak=True, k="Booking.com", t="2 min temu", p="Kalendarze zsynchronizowane, bez podwójnych rezerwacji"),
      dict(ik="💬", k="Asystent AI", t="23:41", p="Odpisał gościowi o późnym przyjeździe po angielsku"),
      dict(ik="🛠", k="Usterka zgłoszona", t="11:15", p="Klimatyzacja · Palm Residence 4 · technik przypisany"),
    ],
    chipy=[("🏠", "Rezerwacja z Airbnb", "kalendarze zaktualizowane w 4 s", ""), ("📊", "Raport dla właściciela", "wysłany automatycznie", ""), ("", "Wszystko w jednym panelu", "", "ciemny")],
    funkcje=[
      ("📅", "Jeden kalendarz", "Booking.com, Airbnb i rezerwacje bezpośrednie w jednym grafiku. Termin zajęty w jednym miejscu znika wszędzie."),
      ("🧹", "Sprzątanie i ekipa", "Zlecenia po każdym wyjeździe, lista kontrolna i zdjęcia z telefonu. Widzisz, co jest gotowe na przyjazd."),
      ("🔑", "Przyjazdy bez telefonów", "Instrukcje, kody i mapa wysyłane gościom automatycznie, w ich języku."),
      ("💰", "Rozliczenia z właścicielami", "Przychody, prowizje i koszty policzone same. Raport miesięczny trafia do każdego właściciela."),
      ("💬", "Asystent AI dla gości", "Odpowiada na pytania 24/7 i przekazuje zespołowi tylko to, co wymaga człowieka."),
      ("📈", "Wyniki na jednym ekranie", "Obłożenie, przychód i średnia cena za noc dla każdego apartamentu i całego portfela."),
    ],
    przed=["Pięć zakładek: Booking, Airbnb, arkusz, WhatsApp, mail", "Podwójne rezerwacje i nerwowe przeprosiny", "Rozliczenia z właścicielami w Excelu do późna", "Ekipa sprzątająca pyta o wszystko na czacie"],
    po=["Jeden panel dla całego zespołu", "Kalendarze zsynchronizowane automatycznie", "Raporty dla właścicieli wysyłają się same", "Każdy widzi swoje zadania na dziś"],
  ),
  "wellness": dict(
    ak="ak-well", branza="Siłownie, SPA i wellness", tytul_krotki="Siłownie i SPA",
    title="System dla siłowni, SPA i wellness | AI for Business 24",
    opis="Karnety, zajęcia, zabiegi i pakiety w jednym systemie. Konta klientów z karnetami, panel recepcji, jeden kalendarz z Booksy, Booking.com i Airbnb.",
    odznaka="System dla siłowni, SPA i wellness",
    h1='Zabiegi, noclegi<br>i pakiety.<br><span class="shine">Jedna rezerwacja.</span>',
    lead="Klient rezerwuje pobyt z rytuałami w kilka kliknięć, płaci online i ma swoje konto z karnetami. Recepcja widzi wszystko w jednym grafiku, razem z Booksy, Bookingiem i Airbnb.",
    ekran="Recepcja · grafik dnia",
    grafik=True,
    zdarzenia=[
      dict(ik="🌿", ak=True, k="Pakiet zarezerwowany", t="teraz", p="Weekend Detox · pokój + 3 rytuały · <em>2 480 zł</em>"),
      dict(ik="📅", k="Booksy → grafik", t="2 min temu", p="Masaż 10:15 wpisany, gabinet zablokowany"),
      dict(ik="🏡", ak=True, k="Booking.com", t="09:12", p="Willa 2 · 2 noce · pokój zamknięty na stronie"),
      dict(ik="🎟", k="Karnet kupiony online", t="08:40", p="10 wejść do sauny · konto klientki zaktualizowane"),
      dict(ik="🎁", ak=True, k="Bon podarunkowy", t="07:55", p="Wysłany e-mailem · <em>600 zł</em>"),
      dict(ik="💬", k="Przypomnienie SMS", t="wczoraj", p="12 klientów dostało przypomnienie o jutrzejszej wizycie"),
    ],
    chipy=[("🌿", "Pakiet zarezerwowany", "pokój + 3 rytuały, zadatek opłacony", ""), ("📅", "Bez podwójnych rezerwacji", "Booksy, Booking, Airbnb, strona", ""), ("", "Recepcja widzi wszystko", "", "ciemny")],
    funkcje=[
      ("🎟", "Karnety i członkostwa", "Sprzedaż online, odnowienia i płatności cykliczne. Klient widzi w koncie, ile wejść mu zostało."),
      ("🏋️", "Zajęcia i trenerzy", "Grafik zajęć z limitem miejsc i listą oczekujących, treningi personalne i wejścia na siłownię."),
      ("🌿", "Pakiety pobytowe", "Nocleg i zabiegi w jednej rezerwacji, z kalendarzem wolnych terminów i gotowym planem dnia."),
      ("👤", "Konto klienta", "Historia wizyt, karnety, bony i „zarezerwuj ponownie” jednym kliknięciem. Stali klienci rezerwują bez prowizji."),
      ("🗓", "Panel recepcji", "Grafik gabinetów i terapeutów, karta klienta, płatności i notatki w jednym miejscu."),
      ("🔗", "Jeden kalendarz", "Booksy, Booking.com, Airbnb i strona w jednym grafiku, bez podwójnych rezerwacji."),
      ("📱", "Aplikacja na telefon", "Klient dodaje stronę do ekranu głównego i ma ją jak aplikację, bez App Store."),
    ],
    przed=["Rezerwacje z telefonu, Booksy i maili przepisywane ręcznie", "Pakiety ustalane w wiadomościach przez kilka dni", "Karnety na papierze albo w zeszycie", "Prowizja od każdej wizyty stałego klienta"],
    po=["Klient sam rezerwuje pakiet i płaci online", "Wszystkie kanały w jednym grafiku", "Karnety i bony w koncie klienta", "Stali klienci rezerwują bezpośrednio, bez prowizji"],
  ),
  "salony": dict(
    ak="ak-salon", branza="Salony beauty i fryzjerskie", tytul_krotki="Salony",
    title="Raporty i system dla salonów beauty | AI for Business 24",
    opis="Panel raportów dla salonów: przychód każdego stanowiska i pracownika, klienci, którzy nie wrócili, przeniesienie danych z Versum lub Booksy bez utraty historii.",
    odznaka="System dla salonów beauty i fryzjerskich",
    h1='Wiesz, ile zarabia<br><span class="shine">każde krzesło.</span>',
    lead="Przychód każdej stylistki, usługi, które zarabiają najwięcej, i klienci, którzy przestali wracać. Wszystko w jednym panelu, z danymi przeniesionymi z Twojego obecnego programu.",
    ekran="Raport salonu · listopad",
    kpi=[("Przychód", "184 320 zł", "+12%"), ("Wizyty", "1 246", ""), ("Śr. paragon", "148 zł", "+9 zł")],
    slupki=[("Kasia", 96), ("Ola", 64), ("Marta", 84), ("Ewa", 38), ("Iga", 72), ("Zosia", 50)],
    zdarzenia=[
      dict(ik="⚠️", ak=True, k="Klienci do odzyskania", t="dziś", p="<em>38 stałych klientek</em> nie było od 60 dni · SMS wysłany"),
      dict(ik="📈", k="Najlepsza usługa", t="listopad", p="Koloryzacja · 31% przychodu przy 18% wizyt"),
      dict(ik="✂️", ak=True, k="Stanowisko 3", t="tydzień", p="Obłożenie 94% · warto dodać godziny w soboty"),
      dict(ik="💬", k="Asystent AI", t="teraz", p="„Która stylistka ma najwięcej powracających klientów?”"),
      dict(ik="🔄", ak=True, k="Migracja danych", t="zakończona", p="20 tys.+ klientów z historią wizyt, bez utraty danych"),
    ],
    chipy=[("📈", "Przychód +12%", "listopad do października", ""), ("⚠️", "38 klientek do odzyskania", "SMS z zaproszeniem wysłany", ""), ("", "Dane z Versum i Booksy w jednym miejscu", "", "ciemny")],
    funkcje=[
      ("📊", "Przychód stanowisk i osób", "Ile zarabia każda stylistka, każde krzesło i każda usługa, dzień po dniu."),
      ("⚠️", "Klienci, którzy nie wrócili", "Lista osób, które przestały przychodzić, i automatyczne zaproszenie z powrotem."),
      ("🔄", "Przeniesienie danych", "Klienci, historia wizyt i usługi z Versum lub Booksy, bez ręcznego przepisywania."),
      ("💬", "Asystent AI w panelu", "Zadajesz pytanie zwykłym językiem i dostajesz odpowiedź z wykresem."),
      ("🏬", "Kilka salonów naraz", "Przełącznik między lokalizacjami i porównanie wyników w jednym widoku."),
      ("📱", "Na telefonie", "Wyniki dnia sprawdzasz w drodze, bez logowania do komputera w salonie."),
    ],
    przed=["Wyniki „na oko” albo z eksportu do Excela", "Nie wiesz, którzy klienci odeszli i dlaczego", "Program do rezerwacji nie pokazuje tego, czego potrzebujesz", "Raporty robione wieczorami, ręcznie"],
    po=["Wszystkie liczby salonu na jednym ekranie", "Lista klientów do odzyskania co tydzień", "Dane przeniesione z obecnego programu", "Pytasz asystenta AI i masz odpowiedź od razu"],
  ),
}

def esc(s): return html.escape(s, quote=True)

def glowa(title, opis, url):
    return f'''<!DOCTYPE html>
<html lang="pl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(opis)}">
  <link rel="canonical" href="https://aiforbusiness24.com{url}">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(opis)}">
  <meta property="og:url" content="https://aiforbusiness24.com{url}">
  <meta property="og:type" content="website">
  <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 512 512'>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/systemy/systemy.css?v={V}">
</head>'''

def nawigacja():
    ON = ' class="on"'
    linki = "\n".join(f'      <a href="{h}"{ON if h == "/systemy/" else ""}>{n}</a>' for h, n in MENU)
    mob = "\n".join(f'    <a href="{h}">{n}</a>' for h, n in MENU)
    return f'''<header class="nav" id="nav">
  <div class="shell">
    <a href="/" class="logo" aria-label="AI for Business 24, strona główna">{LOGO}<span>ai<span class="szary">for</span>business24</span></a>
    <nav class="nav-linki" aria-label="Główne menu">
{linki}
    </nav>
    <div class="nav-prawo">
      <a href="/#contact" class="btn btn-ink">Bezpłatna konsultacja</a>
      <button class="burger" id="burger" aria-label="Menu" aria-expanded="false"><span></span></button>
    </div>
  </div>
  <div class="menu-mob" id="menu-mob">
{mob}
    <a href="/#contact" class="btn btn-ink">Bezpłatna konsultacja</a>
  </div>
</header>'''

def stopka():
    return f'''<footer>
  <div class="shell">
    <a href="/" class="logo">{LOGO}<span>ai<span class="szary">for</span>business24</span></a>
    <nav aria-label="Stopka">
      <a href="/systemy/">Systemy</a>
      <a href="/agenci/">Agenci AI</a>
      <a href="/cennik/">Cennik</a>
      <a href="/blog/">Blog</a>
      <a href="/regulamin/">Regulamin</a>
      <a href="/polityka-prywatnosci/">Polityka prywatności</a>
      <a href="mailto:bartek@aiforbusiness24.com">bartek@aiforbusiness24.com</a>
    </nav>
    <p class="adres">© 2026 AI for Business 24, LLC · 131 Continental Dr, Suite 305, Newark, DE 19713, USA · Tel. <a href="tel:+14453082920">+1 445 308 2920</a>. Wszelkie prawa zastrzeżone.</p>
  </div>
</footer>
<script src="/systemy/systemy.js?v={V}" defer></script>
<script src="/demo/dla.js?v=1" defer></script>
<script src="/czat-agent.js?v=4" defer></script>
</body>
</html>
'''

def ekran(b):
    s = ['<div class="ekran">', f'<div class="ekran-gora"><i></i><i></i><i></i><b>{b["ekran"]}</b><span class="live"><span class="kropka-live"></span>na żywo</span></div>', '<div class="ekran-srodek">']
    if b.get("kpi"):
        s.append('<div class="kpi">' + "".join(f'<div><small>{k}</small><b>{w}{f"<em>{d}</em>" if d else ""}</b></div>' for k, w, d in b["kpi"]) + '</div>')
    if b.get("slupki"):
        s.append('<div class="slupki">' + "".join(f'<div><span style="height:{h}%;animation-delay:{i*0.12:.2f}s"></span><small>{n}</small></div>' for i, (n, h) in enumerate(b["slupki"])) + '</div>')
    if b.get("grafik"):
        g = ['<div class="grafik">', '<span class="gh"></span><span class="gh">Gabinet 1</span><span class="gh">Gabinet 2</span><span class="gh">Sauna</span><span class="gh k4">Pokoje</span>']
        wiersze = [("9:00", ["z:Masaż balijski", "", "z:Pakiet Detox", "k4 b:Willa 2"]),
                   ("10:15", ["b:Booksy", "z:Rytuał twarzy", "", "k4 b:Willa 2"]),
                   ("12:00", ["", "z:Head SPA", "z:Pakiet Detox", "k4 n:Pokój 4"]),
                   ("14:30", ["z:Lomi Lomi", "", "", "k4 n:Pokój 4"])]
        for godz, kom in wiersze:
            g.append(f'<span class="gh">{godz}</span>')
            for k in kom:
                kl = "gc"; tekst = ""
                if k.startswith("k4 "): kl += " k4"; k = k[3:]
                if ":" in k: typ, tekst = k.split(":", 1); kl += " " + typ
                g.append(f'<span class="{kl}">{tekst}</span>')
        g.append('</div>')
        s.append("".join(g))
    s.append('<div class="feed" id="feed"' + (' style="min-height:230px"' if b.get("grafik") or b.get("slupki") else '') + '></div>')
    s.append('</div></div>')
    return "".join(s)

def chipy(b):
    out = []
    for n, (ik, t, m, kl) in enumerate(b["chipy"], 1):
        if kl == "ciemny":
            out.append(f'<div class="chip c{n} ciemny"><span class="kropka-live"></span>{t}</div>')
        else:
            out.append(f'<div class="chip c{n}"><span>{ik}</span><div>{t}<small>{m}</small></div></div>')
    return "\n      ".join(out)

def strona_branzy(slug, b):
    url = f"/systemy/{slug}/"
    inne = "".join(f'<a href="/systemy/{s}/">{x["tytul_krotki"]}</a>' for s, x in BRANZE.items() if s != slug)
    funkcje = "".join(f'<div class="funkcja rv"><span class="ik">{ik}</span><h3>{t}</h3><p>{p}</p></div>' for ik, t, p in b["funkcje"])
    return f'''{glowa(b["title"], b["opis"], url)}
<body class="{b["ak"]}">
{nawigacja()}
<main>
<section class="hero">
  <div class="shell">
    <div class="rv">
      <span class="odznaka"><i></i>{b["odznaka"]}</span>
      <h1>{b["h1"]}</h1>
      <p class="lead">{b["lead"]}</p>
      <div class="hero-cta">
        <a href="/#contact" class="btn btn-ink">Umów bezpłatną konsultację</a>
        <a href="#funkcje" class="btn btn-line">Co potrafi system</a>
      </div>
      <p class="hero-drobne">System budowany pod Twoją firmę · Twoje dane, Twoje procesy · działa na komputerze i telefonie</p>
    </div>
    <div class="ekran-wrap rv" style="transition-delay:.15s">
      {ekran(b)}
      {chipy(b)}
      <p class="przyklad">Przykładowe dane</p>
    </div>
  </div>
</section>

<section class="sekcja szara" id="funkcje">
  <div class="shell">
    <p class="eyebrow rv">{b["branza"]}</p>
    <h2 class="h2 rv">Wszystko, czego potrzebujesz.<br><span class="szary">Nic, czego nie używasz.</span></h2>
    <div class="funkcje">{funkcje}</div>
  </div>
</section>

<section class="sekcja">
  <div class="shell">
    <p class="eyebrow rv">Przed i po</p>
    <h2 class="h2 rv">Mniej aplikacji.<br><span class="szary">Więcej spokoju.</span></h2>
    <div class="porownanie">
      <div class="przed rv"><h3>Dziś</h3><ul>{"".join(f"<li>{x}</li>" for x in b["przed"])}</ul></div>
      <div class="po rv"><h3>Z systemem</h3><ul>{"".join(f"<li>{x}</li>" for x in b["po"])}</ul></div>
    </div>
  </div>
</section>

<section class="shell rv">
  <div class="cta-box">
    <h2>Zobacz, jak to wyglądałoby u Ciebie.</h2>
    <p>Na bezpłatnej rozmowie pokażemy działający prototyp i powiemy, ile kosztowałby system dopasowany do Twojej firmy.</p>
    <a href="/#contact" class="btn">Umów bezpłatną konsultację</a>
  </div>
  <div class="inne"><a href="/systemy/">Wszystkie systemy</a>{inne}</div>
</section>
</main>
<script type="application/json" id="zdarzenia">{json.dumps(b["zdarzenia"], ensure_ascii=False)}</script>
{stopka()}'''

def mini(b, slug, p):
    pierwsze = b["zdarzenia"][:4]
    wiersze = "".join(f'<div class="wiersz"><span>{z["k"]}</span><b>{z["t"]}</b></div>' for z in pierwsze)
    tytul = b["h1"].replace('<br>', ' ').replace('<span class="shine">', '<span>')
    return f'<a href="/systemy/{slug}/" class="ekran {b["ak"]}" data-p="{p}"><div class="ekran-gora"><i></i><i></i><i></i><b>{b["ekran"]}</b><span class="live"><span class="kropka-live"></span>na żywo</span></div><div class="mini"><h4>{tytul}</h4>{wiersze}</div></a>'

def strona_zbiorcza():
    kafle = "".join(f'''<a href="/systemy/{s}/" class="kafel {b["ak"]} rv"><span class="branza">{b["branza"]}</span><h3>{b["tytul_krotki"]}</h3><p>{b["opis"].split(".")[0]}.</p><ul>{"".join(f"<li>{f[1]}</li>" for f in b["funkcje"][:4])}</ul><span class="dalej">Zobacz system →</span></a>''' for s, b in BRANZE.items())
    stos = "".join(mini(b, s, p) for p, (s, b) in enumerate(BRANZE.items()))
    wspolne = [("🔗", "Jeden kalendarz", "Wszystkie kanały rezerwacji w jednym grafiku."),
               ("💬", "Asystent AI", "Odpowiada klientom i odpowiada na Twoje pytania o firmę."),
               ("📊", "Raporty", "Liczby, które naprawdę coś mówią, bez Excela."),
               ("✉️", "Automatyczne wiadomości", "Przypomnienia, potwierdzenia i zaproszenia same wychodzą."),
               ("📱", "Na telefonie", "Działa jak aplikacja, bez instalowania ze sklepu.")]
    w = "".join(f'<div class="rv"><span>{a}</span><b>{t}</b><p>{p}</p></div>' for a, t, p in wspolne)
    opis = "Budujemy systemy szyte na miarę branży: zarządzanie apartamentami, rezerwacje dla wellness i SPA, raporty dla salonów. Jeden system zamiast pięciu aplikacji."
    return f'''{glowa("Systemy szyte na miarę: apartamenty, wellness, salony | AI for Business 24", opis, "/systemy/")}
<body>
{nawigacja()}
<main>
<section class="hero">
  <div class="shell">
    <div class="rv">
      <span class="odznaka"><span class="kropka-live"></span>Systemy szyte na miarę branży</span>
      <h1>Jeden system<br>zamiast <span class="shine" style="--ak:#0A0A0A">pięciu<br>aplikacji.</span></h1>
      <p class="lead">Budujemy systemy dopasowane do tego, jak naprawdę działa Twoja firma: rezerwacje, kalendarze, konta klientów, raporty i asystent AI w jednym miejscu.</p>
      <div class="hero-cta">
        <a href="/#contact" class="btn btn-ink">Umów bezpłatną konsultację</a>
        <a href="#branze" class="btn btn-line">Zobacz systemy</a>
      </div>
      <p class="hero-drobne">Prototyp na Twoich danych przed decyzją · wdrożenie pod klucz · opieka po starcie</p>
    </div>
    <div class="ekran-wrap rv" style="transition-delay:.15s">
      <div class="stos">{stos}</div>
    </div>
  </div>
</section>

<section class="sekcja szara" id="branze">
  <div class="shell">
    <p class="eyebrow rv">Branże</p>
    <h2 class="h2 rv">Trzy branże.<br><span class="szary">Ten sam efekt: wszystko w jednym miejscu.</span></h2>
    <div class="kafle">{kafle}</div>
  </div>
</section>

<section class="sekcja">
  <div class="shell">
    <p class="eyebrow rv">W każdym systemie</p>
    <h2 class="h2 rv">Fundament, który już działa.<br><span class="szary">Reszta pod Ciebie.</span></h2>
    <div class="wspolne">{w}</div>
  </div>
</section>

<section class="sekcja szara">
  <div class="shell">
    <p class="eyebrow rv">Jak pracujemy</p>
    <h2 class="h2 rv">Najpierw widzisz.<br><span class="szary">Potem decydujesz.</span></h2>
    <div class="kroki">
      <div class="rv"><small>01</small><h3>Rozmowa</h3><p>Pokazujesz, jak dziś pracuje Twoja firma i co zabiera najwięcej czasu.</p></div>
      <div class="rv"><small>02</small><h3>Prototyp</h3><p>Dostajesz klikalny prototyp całego systemu, zanim podejmiesz decyzję.</p></div>
      <div class="rv"><small>03</small><h3>Wdrożenie i opieka</h3><p>Przenosimy dane, szkolimy zespół i zostajemy z Tobą po starcie.</p></div>
    </div>
  </div>
</section>

<section class="shell rv" style="margin-top:110px">
  <div class="cta-box">
    <h2>Masz firmę w innej branży?</h2>
    <p>Fundament jest ten sam. Opowiedz, jak pracujecie, a pokażemy, jak mógłby wyglądać system dla Ciebie.</p>
    <a href="/#contact" class="btn">Umów bezpłatną konsultację</a>
  </div>
</section>
</main>
{stopka()}'''

def zapisz(sciezka, tresc):
    p = os.path.join(ROOT, sciezka); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(tresc); print("zapisano", sciezka)

zapisz("systemy/index.html", strona_zbiorcza())
for slug, b in BRANZE.items():
    zapisz(f"systemy/{slug}/index.html", strona_branzy(slug, b))
