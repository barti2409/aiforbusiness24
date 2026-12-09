#!/usr/bin/env python3
"""Generuje /systemy/ i podstrony branżowe (07.12.2026). Uruchom: python3 _build/build-systemy.py
Treść jest tutaj, wygląd w /systemy/systemy.css, zachowanie w /systemy/systemy.js (podbij ?v= przy zmianach).
Bez nazw prawdziwych firm: na ekranach tylko przykładowe dane."""
import json, os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = 6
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
  ),  "kliniki": dict(
    ak="ak-klinika", branza="Kliniki i gabinety", tytul_krotki="Kliniki i gabinety",
    title="System dla klinik i gabinetów (fizjoterapia, stomatologia, weterynaria) | AI for Business 24",
    opis="Grafik specjalistów i gabinetów, rejestracja online, przypomnienia SMS, karta pacjenta i raporty przychodu w jednym systemie.",
    odznaka="System dla klinik i gabinetów",
    h1='Pełny grafik.<br><span class="shine">Zero pustych godzin.</span>',
    lead="Pacjenci zapisują się sami, dostają przypomnienia i rzadziej nie przychodzą. Rejestracja widzi grafik wszystkich specjalistów i gabinetów, a Ty przychód każdego z nich.",
    ekran="Rejestracja · dziś",
    kpi=[("Wizyty dziś", "46", ""), ("Nieobecności", "2%", "−7 pp"), ("Obłożenie", "91%", "+8%")],
    zdarzenia=[
      dict(ik="📅", ak=True, k="Rejestracja online", t="teraz", p="Fizjoterapia · wt 16:30 · pierwsza wizyta"),
      dict(ik="💬", k="Przypomnienie SMS", t="wczoraj", p="<em>38 pacjentów</em> potwierdziło jutrzejszą wizytę"),
      dict(ik="🔄", ak=True, k="Zwolnione miejsce", t="09:12", p="Termin 11:00 zaproponowany osobie z listy oczekujących"),
      dict(ik="🩺", k="Karta pacjenta", t="08:40", p="Plan leczenia i notatki z poprzednich wizyt"),
      dict(ik="📊", ak=True, k="Raport miesiąca", t="1 grudnia", p="Przychód każdego specjalisty i gabinetu"),
    ],
    chipy=[("📅", "Zapis online 24/7", "bez dzwonienia na rejestrację", ""), ("💬", "Mniej nieobecności", "przypomnienia i potwierdzenia SMS", ""), ("", "Grafik całej przychodni", "", "ciemny")],
    funkcje=[
      ("📅", "Grafik specjalistów", "Wszyscy specjaliści i gabinety w jednym widoku, z przerwami i urlopami."),
      ("🌐", "Zapis online", "Pacjent sam wybiera termin na stronie albo w wiadomości od asystenta AI."),
      ("💬", "Przypomnienia i potwierdzenia", "SMS i e-mail przed wizytą. Odwołany termin od razu trafia do kolejnej osoby."),
      ("🩺", "Karta pacjenta", "Historia wizyt, plan leczenia, notatki i pliki w jednym miejscu."),
      ("💳", "Płatności i pakiety", "Zadatki, pakiety wizyt i rozliczenia, bez zeszytu przy recepcji."),
      ("📊", "Raporty", "Przychód i obłożenie każdego specjalisty, gabinetu i usługi."),
    ],
    przed=["Telefon dzwoni cały dzień, rejestracja nie nadąża", "Puste godziny po nieodwołanych wizytach", "Grafik w kilku miejscach naraz", "Wyniki liczone ręcznie na koniec miesiąca"],
    po=["Pacjenci zapisują się sami, także wieczorem", "Przypomnienia ograniczają nieobecności", "Jeden grafik dla całej przychodni", "Przychód każdego specjalisty na bieżąco"],
  ),
  "sprzatanie": dict(
    ak="ak-sprzat", branza="Firmy sprzątające i serwisowe", tytul_krotki="Sprzątanie i serwis",
    title="System dla firm sprzątających i serwisowych | AI for Business 24",
    opis="Zlecenia, grafik ekip, zadania w telefonie pracownika ze zdjęciami, rozliczenia z klientami i godziny pracy w jednym systemie.",
    odznaka="System dla firm sprzątających i serwisowych",
    h1='Każda ekipa wie,<br><span class="shine">gdzie jechać.</span>',
    lead="Zlecenia trafiają do grafiku, ekipa ma zadania i listę kontrolną w telefonie, a klient dostaje zdjęcia po skończonej pracy. Rozliczenia i godziny liczą się same.",
    ekran="Zlecenia · dziś",
    kpi=[("Zlecenia dziś", "27", ""), ("Ekipy w terenie", "8", ""), ("Grudzień", "84 600 zł", "+14%")],
    zdarzenia=[
      dict(ik="🧹", ak=True, k="Zlecenie zakończone", t="teraz", p="Biuro, ul. Prosta · lista kontrolna ✓ · <em>6 zdjęć</em>"),
      dict(ik="📍", k="Ekipa 3 na miejscu", t="10:42", p="Start pracy potwierdzony w telefonie"),
      dict(ik="📅", ak=True, k="Nowe zlecenie", t="09:15", p="Sprzątanie po remoncie · czwartek · przypisane do ekipy 2"),
      dict(ik="⏱", k="Godziny pracy", t="tydzień", p="Ewidencja każdego pracownika liczona automatycznie"),
      dict(ik="🧾", ak=True, k="Rozliczenie klienta", t="1 grudnia", p="Zestawienie usług i faktura dla <em>14 klientów</em>"),
    ],
    chipy=[("🧹", "Zlecenie zakończone", "zdjęcia wysłane klientowi", ""), ("📅", "Grafik ekip", "kto, gdzie i o której", ""), ("", "Wszystko w telefonie pracownika", "", "ciemny")],
    funkcje=[
      ("📅", "Grafik ekip", "Zlecenia stałe i jednorazowe przypisane do ludzi, z dojazdami i godzinami."),
      ("📱", "Zadania w telefonie", "Pracownik widzi adres, zakres i listę kontrolną, a na koniec dodaje zdjęcia."),
      ("📸", "Raport dla klienta", "Klient automatycznie dostaje potwierdzenie i zdjęcia wykonanej pracy."),
      ("⏱", "Godziny i wypłaty", "Ewidencja czasu pracy każdej osoby, gotowa do rozliczenia."),
      ("🧾", "Rozliczenia z klientami", "Zestawienia usług za miesiąc i dane do faktur bez przepisywania."),
      ("💬", "Zgłoszenia i reklamacje", "Klient zgłasza problem, ekipa dostaje zadanie z terminem."),
    ],
    przed=["Grafik w arkuszu i ciągłe telefony do ekip", "Klient pyta, czy praca była zrobiona", "Godziny pracy zbierane z kartek i wiadomości", "Rozliczenia z klientami na koniec miesiąca ręcznie"],
    po=["Każda ekipa ma plan dnia w telefonie", "Zdjęcia i potwierdzenie idą do klienta same", "Ewidencja godzin liczy się automatycznie", "Rozliczenia gotowe jednym kliknięciem"],
  ),
  "szkoly": dict(
    ak="ak-szkola", branza="Szkoły językowe, tańca i kursy", tytul_krotki="Szkoły i kursy",
    title="System dla szkół językowych, tańca i kursów | AI for Business 24",
    opis="Grupy, zapisy online, obecności, płatności cykliczne i przypomnienia o zaległościach, grafik sal i lektorów w jednym systemie.",
    odznaka="System dla szkół i kursów",
    h1='Zapisy, obecności<br>i płatności.<br><span class="shine">Same się liczą.</span>',
    lead="Kursanci zapisują się online i płacą cyklicznie, lektorzy sprawdzają obecność w telefonie, a Ty widzisz, kto zalega z płatnością i które grupy się zapełniają.",
    ekran="Szkoła · ten tydzień",
    kpi=[("Kursanci", "312", "+24"), ("Opłacone", "94%", "+6 pp"), ("Grupy", "28", "")],
    zdarzenia=[
      dict(ik="📝", ak=True, k="Zapis online", t="teraz", p="Angielski B1 · wieczorowa · <em>ostatnie miejsce</em>"),
      dict(ik="✅", k="Obecność", t="18:05", p="Grupa Salsa 2 · 11 z 12 osób · sprawdzone w telefonie"),
      dict(ik="💳", ak=True, k="Płatność cykliczna", t="1 grudnia", p="<em>286 opłat</em> pobranych automatycznie"),
      dict(ik="⏰", k="Przypomnienie o płatności", t="3 grudnia", p="Wysłane do 9 osób z zaległością"),
      dict(ik="🏫", ak=True, k="Grafik sal", t="tydzień", p="Sala 2 wolna we wtorki 19:00 · nowa grupa?"),
    ],
    chipy=[("📝", "Zapisy online", "grupy zapełniają się same", ""), ("💳", "Płatności cykliczne", "mniej zaległości", ""), ("", "Obecności w telefonie lektora", "", "ciemny")],
    funkcje=[
      ("📝", "Zapisy online", "Kursant wybiera grupę i poziom, podpisuje regulamin i płaci, bez maili w tę i z powrotem."),
      ("💳", "Płatności cykliczne", "Opłaty miesięczne pobierane automatycznie, przypomnienia dla zalegających."),
      ("✅", "Obecności w telefonie", "Lektor albo instruktor zaznacza obecność jednym kliknięciem."),
      ("🏫", "Grafik sal i prowadzących", "Kto, gdzie i kiedy prowadzi zajęcia, bez nakładających się terminów."),
      ("👤", "Konto kursanta i rodzica", "Plan zajęć, płatności, odrabianie lekcji i wiadomości od szkoły."),
      ("📊", "Raporty", "Zapełnienie grup, przychód i odpływ kursantów miesiąc do miesiąca."),
    ],
    przed=["Zapisy przez telefon, Messengera i formularze", "Płatności sprawdzane ręcznie na wyciągu", "Obecności na kartkach", "Nie wiadomo, które grupy się opłacają"],
    po=["Kursanci zapisują się i płacą online", "Zaległości przypominają się same", "Obecności w telefonie prowadzącego", "Przychód i zapełnienie każdej grupy na jednym ekranie"],
  ),
  "warsztaty": dict(
    ak="ak-warsztat", branza="Warsztaty samochodowe i serwisy", tytul_krotki="Warsztaty i serwisy",
    title="System dla warsztatów samochodowych i serwisów | AI for Business 24",
    opis="Zlecenia napraw, status dla klienta SMS-em, przypomnienia o przeglądach, części i rozliczenia mechaników w jednym systemie.",
    odznaka="System dla warsztatów i serwisów",
    h1='„Czy auto gotowe?”<br><span class="shine">Klient wie sam.</span>',
    lead="Każde zlecenie ma swój status, a klient dostaje SMS, gdy auto jest gotowe. Mechanicy widzą swoje naprawy w telefonie, a Ty przychód z każdego stanowiska.",
    ekran="Warsztat · dziś",
    kpi=[("Auta w serwisie", "12", ""), ("Gotowe dziś", "7", ""), ("Grudzień", "96 400 zł", "+11%")],
    zdarzenia=[
      dict(ik="🚗", ak=True, k="Auto gotowe", t="teraz", p="Golf VII · wymiana rozrządu · <em>SMS do klienta wysłany</em>"),
      dict(ik="🔧", k="Zlecenie przyjęte", t="09:20", p="Octavia · diagnostyka + klocki · stanowisko 2"),
      dict(ik="📦", ak=True, k="Część zamówiona", t="10:05", p="Pompa wody · dostawa jutro 8:00"),
      dict(ik="⏰", k="Przypomnienie o przeglądzie", t="wczoraj", p="<em>23 klientów</em> dostało SMS z propozycją terminu"),
      dict(ik="🧾", ak=True, k="Rozliczenie", t="17:30", p="Robocizna i części gotowe do faktury"),
    ],
    chipy=[("🚗", "Auto gotowe", "klient dostał SMS", ""), ("⏰", "Przegląd za miesiąc", "przypomnienie wysłane samo", ""), ("", "Każde zlecenie ma status", "", "ciemny")],
    funkcje=[
      ("🔧", "Zlecenia napraw", "Przyjęcie auta, zakres prac, zdjęcia usterek i akceptacja kosztów przez klienta."),
      ("📲", "Status dla klienta", "SMS, gdy auto jest w naprawie, gotowe albo potrzebna jest zgoda na dodatkowe prace."),
      ("⏰", "Przypomnienia", "Przegląd, wymiana oleju, opony sezonowe. Klienci wracają, bo ktoś im przypomniał."),
      ("📦", "Części i magazyn", "Zamówienia części powiązane ze zleceniem, stan magazynu na bieżąco."),
      ("👨‍🔧", "Mechanicy w telefonie", "Każdy widzi swoje zlecenia na dziś i zaznacza wykonane prace."),
      ("📊", "Raporty", "Przychód z robocizny i części, obłożenie stanowisk, najlepsi klienci."),
    ],
    przed=["Zlecenia na kartkach przyczepionych do kluczyków", "Telefon co chwilę: „czy auto już gotowe?”", "Klienci zapominają o przeglądach i jadą gdzie indziej", "Rozliczenia mechaników liczone ręcznie"],
    po=["Każde zlecenie ze statusem i historią auta", "Klient dostaje SMS sam, bez dzwonienia", "Przypomnienia sprowadzają klientów z powrotem", "Robocizna i części policzone automatycznie"],
  ),
  "remonty": dict(
    ak="ak-remont", branza="Firmy remontowe i budowlane", tytul_krotki="Remonty i budowy",
    title="System dla firm remontowych i budowlanych | AI for Business 24",
    opis="Wyceny, ekipy na kilku budowach, zadania i zdjęcia z budowy w telefonie, materiały i rozliczenia etapów w jednym systemie.",
    odznaka="System dla firm remontowych i budowlanych",
    h1='Pięć budów naraz.<br><span class="shine">Wszystko pod kontrolą.</span>',
    lead="Wyceny w godzinę zamiast tygodnia, ekipy z planem dnia w telefonie, zdjęcia postępu dla inwestora i rozliczenia każdego etapu. Widzisz, która budowa zarabia, a która przepala pieniądze.",
    ekran="Budowy · ten tydzień",
    kpi=[("Budowy w toku", "5", ""), ("Etapy do rozliczenia", "3", ""), ("Marża", "24%", "+3 pp")],
    zdarzenia=[
      dict(ik="🏗️", ak=True, k="Etap zakończony", t="teraz", p="Łazienka, ul. Lipowa · <em>12 zdjęć</em> wysłanych inwestorowi"),
      dict(ik="📐", k="Wycena wysłana", t="10:40", p="Remont mieszkania 64 m² · <em>58 400 zł</em>"),
      dict(ik="🧱", ak=True, k="Materiały", t="09:15", p="Płytki i klej zamówione pod etap 2"),
      dict(ik="👷", k="Ekipa 2", t="07:30", p="Plan dnia i lista zadań w telefonie"),
      dict(ik="💰", ak=True, k="Rozliczenie etapu", t="wczoraj", p="Faktura za etap 1 · koszty vs. wycena"),
    ],
    chipy=[("📐", "Wycena w godzinę", "z Twoimi stawkami", ""), ("🏗️", "Zdjęcia dla inwestora", "po każdym etapie", ""), ("", "Marża każdej budowy", "", "ciemny")],
    funkcje=[
      ("📐", "Wyceny", "Kosztorys ze stawkami i materiałami, gotowa oferta PDF dla klienta tego samego dnia."),
      ("🏗️", "Budowy i etapy", "Harmonogram każdej budowy, etapy, terminy i kto za co odpowiada."),
      ("📱", "Ekipy w telefonie", "Plan dnia, zadania, zdjęcia postępu i zgłaszanie problemów prosto z budowy."),
      ("🧱", "Materiały", "Zamówienia pod etapy, koszty materiałów przypisane do budowy."),
      ("📸", "Raport dla inwestora", "Zdjęcia i postęp prac wysyłane automatycznie, mniej telefonów."),
      ("💰", "Rozliczenia i marża", "Koszty kontra wycena dla każdej budowy, etapy gotowe do faktury."),
    ],
    przed=["Wyceny pisane wieczorami przez kilka dni", "Ekipy dzwonią po instrukcje, inwestor po zdjęcia", "Materiały zamawiane na ostatnią chwilę", "Dopiero na koniec wiadomo, czy budowa się opłaciła"],
    po=["Wycena gotowa tego samego dnia", "Ekipy mają plan, inwestor dostaje postęp sam", "Materiały zamawiane pod etapy", "Marża każdej budowy na bieżąco"],
  ),
  "catering": dict(
    ak="ak-catering", branza="Catering i eventy", tytul_krotki="Catering i eventy",
    title="System dla firm cateringowych i eventowych | AI for Business 24",
    opis="Zamówienia z wielu kanałów, kalendarz eventów, menu i kalkulacja na osobę, lista zakupów, kuchnia i dostawy w jednym systemie.",
    odznaka="System dla cateringu i eventów",
    h1='Zamówienia, menu<br>i dostawy.<br><span class="shine">Jeden kalendarz.</span>',
    lead="Zamówienia z telefonu, maila i formularza trafiają w jedno miejsce. Kuchnia widzi, co ma przygotować, kierowca, gdzie jechać, a Ty, ile zarabiasz na każdym evencie.",
    ekran="Catering · ten tydzień",
    kpi=[("Eventy", "9", ""), ("Porcje", "1 240", ""), ("Grudzień", "142 300 zł", "+18%")],
    zdarzenia=[
      dict(ik="🍽️", ak=True, k="Nowe zamówienie", t="teraz", p="Wigilia firmowa · 80 osób · <em>zaliczka opłacona</em>"),
      dict(ik="📋", k="Lista zakupów", t="08:00", p="Wygenerowana z menu na 3 eventy"),
      dict(ik="👨‍🍳", ak=True, k="Kuchnia", t="dziś", p="Plan produkcji na jutro · 420 porcji"),
      dict(ik="🚚", k="Dostawa", t="12:30", p="Kierowca 1 · 2 adresy · potwierdzenie ze zdjęciem"),
      dict(ik="💰", ak=True, k="Kalkulacja", t="wczoraj", p="Koszt na osobę i marża dla każdego eventu"),
    ],
    chipy=[("🍽️", "Zamówienie z zaliczką", "opłacone online", ""), ("📋", "Lista zakupów", "liczy się z menu", ""), ("", "Kuchnia i dostawy w jednym planie", "", "ciemny")],
    funkcje=[
      ("🍽️", "Zamówienia", "Telefon, mail, formularz i stali klienci w jednym miejscu, z zaliczką płatną online."),
      ("📅", "Kalendarz eventów", "Wszystkie eventy i dostawy na jednym grafiku, bez nakładania się terminów."),
      ("🧮", "Menu i kalkulacja", "Koszt na osobę, marża i oferta dla klienta liczone z Twoich przepisów."),
      ("📋", "Lista zakupów i produkcja", "Ile czego kupić i ugotować na dany dzień, wyliczone z zamówień."),
      ("🚚", "Dostawy", "Trasa i adresy dla kierowców, potwierdzenie dostawy ze zdjęciem."),
      ("📊", "Raporty", "Przychód, koszt i marża każdego eventu i stałego klienta."),
    ],
    przed=["Zamówienia w telefonie, mailu i zeszycie", "Lista zakupów liczona ręcznie na kartce", "Kuchnia dopytuje, co dokładnie robić", "Marża eventu znana dopiero po fakcie"],
    po=["Wszystkie zamówienia w jednym kalendarzu", "Zakupy i produkcja wyliczone z menu", "Kuchnia i kierowcy mają plan w telefonie", "Kalkulacja i marża przed podpisaniem umowy"],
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
<script src="/demo/dla.js?v=5" defer></script>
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
    # Strona sprzedaży usługi (09.12.2026): systemy szyte na miarę dla wielu branż, case studies bez nazw firm, proces z cenami, kalkulator.
    kafle = "".join(f'''<a href="/systemy/{s}/" class="kafel {b["ak"]} rv"><span class="branza">{b["branza"]}</span><h3>{b["tytul_krotki"]}</h3><p>{b["opis"].split(".")[0]}.</p><ul>{"".join(f"<li>{f[1]}</li>" for f in b["funkcje"][:4])}</ul><span class="dalej">Zobacz przykład →</span></a>''' for s, b in BRANZE.items())
    stos = "".join(mini(b, s, p) for p, (s, b) in enumerate(list(BRANZE.items())[:3]))
    wspolne = [("🔗", "Kalendarz i rezerwacje", "Wszystkie kanały w jednym grafiku, bez podwójnych terminów."),
               ("👥", "Klienci i zespół", "Konta klientów, zadania dla pracowników w telefonie."),
               ("📊", "Raporty", "Liczby, które naprawdę coś mówią, bez Excela."),
               ("✉️", "Automatyczne wiadomości", "Przypomnienia, potwierdzenia i zaproszenia same wychodzą."),
               ("💬", "Asystent AI", "Odpowiada klientom i na Twoje pytania o firmę."),
               ("🔄", "Przeniesienie danych", "Z Excela, Booksy, Versum, Beds24 i innych programów.")]
    w = "".join(f'<div class="rv"><span>{a}</span><b>{t}</b><p>{p}</p></div>' for a, t, p in wspolne)
    case = [
      ("apartamenty", "ak-apart", "Najem krótkoterminowy · Phuket", "Firma zarządzająca ponad 100 apartamentami",
       "Rezerwacje z Booking.com i Airbnb, sprzątanie, check-iny i rozliczenia z właścicielami w kilku aplikacjach i arkuszach.",
       "Jeden panel: wspólny kalendarz kanałów, zadania dla ekipy w telefonie, instrukcje dla gości i raporty dla właścicieli.",
       ["100+ apartamentów w jednym systemie", "Kalendarze Booking.com i Airbnb zsynchronizowane", "Raporty dla właścicieli wysyłane automatycznie"]),
      ("wellness", "ak-well", "Wellness i noclegi · Polska", "Kompleks wellness z noclegami i zabiegami",
       "Pakiety ustalane w wiadomościach, zabiegi w Booksy, noclegi w Booking.com, karnety i bony bez sprzedaży online.",
       "System, w którym klient sam rezerwuje pakiet i płaci online, konto klienta z karnetami i jeden kalendarz dla recepcji.",
       ["Klikalny prototyp całego systemu przed decyzją", "Wdrożenie zaplanowane na 2 tygodnie", "Booksy, Booking.com i strona w jednym grafiku"]),
      ("salony", "ak-salon", "Salony fryzjerskie · Warszawa", "Salony z wieloletnią historią w Versum",
       "Wyniki salonu z eksportów do Excela, brak wiedzy, które klientki przestały przychodzić i ile zarabia każde stanowisko.",
       "Panel raportów na danych przeniesionych z Versum: przychód stylistek i usług, klientki do odzyskania, asystent AI.",
       ["Ponad 20 tys. klientów przeniesionych z historią wizyt", "Przychód każdej stylistki i usługi dzień po dniu", "Kilka salonów w jednym panelu"]),
    ]
    karty = "".join(f'''<a href="/systemy/{sl}/" class="case {ak} rv"><span class="branza">{br}</span><h3>{t}</h3>
      <div class="case-wiersz"><b>Problem</b><p>{pr}</p></div><div class="case-wiersz"><b>Co zbudowaliśmy</b><p>{co}</p></div>
      <ul class="case-liczby">{"".join(f"<li>{x}</li>" for x in li)}</ul><span class="dalej">Zobacz, jak wygląda →</span></a>''' for sl, ak, br, t, pr, co, li in case)
    dlakogo = ["Kliniki i gabinety", "Firmy sprzątające i serwisowe", "Szkoły językowe i tańca", "Salony beauty", "Siłownie, SPA i wellness", "Najem krótkoterminowy", "Warsztaty i serwisy", "Firmy remontowe", "Catering i eventy", "Przedszkola i żłobki", "Zarządcy nieruchomości"]
    chipy = "".join(f'<span>{x}</span>' for x in dlakogo)
    opis = "Budujemy wewnętrzne systemy szyte na miarę firm usługowych: grafik, rezerwacje, zespół w telefonie, klienci, płatności i raporty w jednym miejscu. Prototyp na Twoich danych przed decyzją."
    return f'''{glowa("Systemy szyte na miarę dla firm usługowych | AI for Business 24", opis, "/systemy/")}
<body>
{nawigacja()}
<main>
<section class="hero">
  <div class="shell">
    <div class="rv">
      <span class="odznaka"><span class="kropka-live"></span>Wewnętrzne systemy dla firm usługowych</span>
      <h1>Jeden system<br>zamiast <span class="shine" style="--ak:#0A0A0A">pięciu<br>aplikacji.</span></h1>
      <p class="lead">Budujemy system dopasowany do tego, jak naprawdę działa Twoja firma: grafik, rezerwacje, zespół w telefonie, klienci, płatności i raporty. Zamiast Excela, WhatsAppa i kilku programów naraz.</p>
      <div class="hero-cta">
        <a href="/#contact" class="btn btn-ink">Umów bezpłatną rozmowę</a>
        <a href="#case" class="btn btn-line">Zobacz realizacje</a>
      </div>
      <p class="hero-drobne">Prototyp na Twoich danych przed decyzją · wdrożenie w 2–4 tygodnie · opieka po starcie</p>
    </div>
    <div class="ekran-wrap rv" style="transition-delay:.15s">
      <div class="stos">{stos}</div>
    </div>
  </div>
</section>

<section class="sekcja">
  <div class="shell">
    <p class="eyebrow rv">Dla kogo</p>
    <h2 class="h2 rv">Firmy, w których dużo się dzieje.<br><span class="szary">5–50 osób, terminy, zlecenia, ludzie w terenie.</span></h2>
    <div class="dlakogo rv">{chipy}</div>
    <div class="znaki rv">
      <div><b>Pracujecie na Excelu, WhatsAppie i kilku aplikacjach naraz</b></div>
      <div><b>Właściciel gasi pożary zamiast patrzeć na liczby</b></div>
      <div><b>Ten sam problem wraca co tydzień i nikt go nie mierzy</b></div>
    </div>
  </div>
</section>

<section class="sekcja szara" id="case">
  <div class="shell">
    <p class="eyebrow rv">Realizacje</p>
    <h2 class="h2 rv">Trzy różne branże.<br><span class="szary">Ten sam sposób pracy.</span></h2>
    <div class="casy">{karty}</div>
    <p class="drobne rv">Nazw klientów nie podajemy. Ekrany w przykładach pokazują dane poglądowe.</p>
  </div>
</section>

<section class="sekcja">
  <div class="shell">
    <p class="eyebrow rv">Jak pracujemy</p>
    <h2 class="h2 rv">Najpierw widzisz system.<br><span class="szary">Potem decydujesz.</span></h2>
    <div class="kroki kroki4">
      <div class="rv"><small>01</small><h3>Rozmowa</h3><p>30–45 minut: jak dziś pracuje firma, gdzie ucieka czas i pieniądze.</p><span class="cena">bezpłatnie</span></div>
      <div class="rv"><small>02</small><h3>Prototyp na Twoich danych</h3><p>Klikalny system z Twoją nazwą, procesami i danymi. Widzisz go, zanim zdecydujesz.</p><span class="cena">od 990 zł, odliczane od wdrożenia</span></div>
      <div class="rv"><small>03</small><h3>Wdrożenie</h3><p>Stała cena za zakres z prototypu. Przenosimy dane i szkolimy zespół. Płatność w 2 częściach: na start i po zakończeniu.</p><span class="cena">Start od 5 900 zł · Pełny system od 9 900 zł</span></div>
      <div class="rv"><small>04</small><h3>Opieka i rozwój</h3><p>Hosting, kopie zapasowe, poprawki i wsparcie na WhatsAppie. Z rozwojem: co miesiąc nowe funkcje.</p><span class="cena">590 zł / mies. · z rozwojem 990 zł</span></div>
    </div>
    <div class="pakiety">
      <div class="rv"><span class="pk-et">Start</span><h3>od 5 900 zł</h3><p>Jeden obszar firmy, np. zapisy online z przypomnieniami i grafikiem albo zlecenia z zadaniami w telefonie pracownika. Wdrożenie ok. tygodnia.</p></div>
      <div class="rv pk-wyr"><span class="pk-et">Pełny system</span><h3>od 9 900 zł</h3><p>Wszystko, czego potrzebuje firma: rezerwacje, zespół, klienci, płatności, raporty i asystent AI. Wdrożenie 2–4 tygodnie.</p></div>
    </div>
  </div>
</section>

<section class="sekcja szara" id="kalkulator">
  <div class="shell">
    <p class="eyebrow rv">Kalkulator</p>
    <h2 class="h2 rv">Ile kosztuje Cię dzisiejszy chaos?<br><span class="szary">Twoje liczby, nie nasze obietnice.</span></h2>
    <div class="kalk rv">
      <div class="kalk-pola">
        <label>Osoby, które koordynują pracę (recepcja, biuro, Ty) <b id="kOsobyW">3</b><input type="range" id="kOsoby" min="1" max="20" value="3"></label>
        <label>Godziny tygodniowo na osobę na ręczną robotę (telefony, grafik, Excel, przepisywanie) <b id="kGodzW">8 h</b><input type="range" id="kGodz" min="1" max="30" value="8"></label>
        <label>Koszt godziny pracy <b id="kStawkaW">50 zł</b><input type="range" id="kStawka" min="25" max="200" step="5" value="50"></label>
        <label>Klienci tracone w miesiącu (nieodebrany telefon, zapomniany termin, brak przypomnienia) <b id="kKlienciW">10</b><input type="range" id="kKlienci" min="0" max="100" value="10"></label>
        <label>Średnia wartość klienta / zlecenia <b id="kWartoscW">250 zł</b><input type="range" id="kWartosc" min="50" max="3000" step="50" value="250"></label>
      </div>
      <div class="kalk-wynik" aria-live="polite">
        <div class="kalk-et">Miesięcznie tracisz około</div>
        <div class="kalk-kw" id="kWynik">–</div>
        <p id="kRozbicie"></p>
        <p class="kalk-por">System z opieką od 590 zł miesięcznie. <span id="kZwrot"></span></p>
        <a href="/#contact" class="btn btn-ink">Porozmawiajmy o Twojej firmie</a>
      </div>
    </div>
  </div>
</section>

<section class="sekcja" id="branze">
  <div class="shell">
    <p class="eyebrow rv">Przykłady systemów</p>
    <h2 class="h2 rv">Zobacz, jak to wygląda<br><span class="szary">w różnych branżach.</span></h2>
    <div class="kafle">{kafle}</div>
  </div>
</section>

<section class="sekcja szara">
  <div class="shell">
    <p class="eyebrow rv">W każdym systemie</p>
    <h2 class="h2 rv">Fundament, który już działa.<br><span class="szary">Reszta pod Ciebie.</span></h2>
    <div class="wspolne">{w}</div>
  </div>
</section>

<section class="shell rv" style="margin-top:110px">
  <div class="cta-box">
    <h2>Twojej branży nie ma na liście?</h2>
    <p>Fundament jest ten sam. Opowiedz w 30 minut, jak pracujecie, a pokażemy, jak mógłby wyglądać system dla Ciebie.</p>
    <a href="/#contact" class="btn">Umów bezpłatną rozmowę</a>
  </div>
</section>
</main>
<script>
(function () {{
  var $ = function (id) {{ return document.getElementById(id); }};
  var zl = function (v) {{ return Math.round(v).toLocaleString("pl-PL") + " zł"; }};
  function licz() {{
    var o = +$("kOsoby").value, g = +$("kGodz").value, st = +$("kStawka").value, k = +$("kKlienci").value, w = +$("kWartosc").value;
    $("kOsobyW").textContent = o; $("kGodzW").textContent = g + " h"; $("kStawkaW").textContent = st + " zł"; $("kKlienciW").textContent = k; $("kWartoscW").textContent = zl(w);
    var czas = o * g * 4.3 * st * 0.6, klienci = k * w * 0.5, razem = czas + klienci;
    $("kWynik").textContent = zl(razem);
    $("kRozbicie").textContent = "Czas zespołu: " + zl(czas) + " (zakładamy, że system przejmie 60% ręcznej roboty) · utraceni klienci: " + zl(klienci) + " (zakładamy, że odzyskasz połowę).";
    $("kZwrot").textContent = razem > 590 ? "To ok. " + Math.max(1, Math.round(razem / 590)) + "× więcej niż abonament." : "";
  }}
  ["kOsoby", "kGodz", "kStawka", "kKlienci", "kWartosc"].forEach(function (id) {{ $(id).addEventListener("input", licz); }});
  licz();
}})();
</script>
{stopka()}'''

def zapisz(sciezka, tresc):
    p = os.path.join(ROOT, sciezka); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(tresc); print("zapisano", sciezka)

zapisz("systemy/index.html", strona_zbiorcza())
for slug, b in BRANZE.items():
    zapisz(f"systemy/{slug}/index.html", strona_branzy(slug, b))
