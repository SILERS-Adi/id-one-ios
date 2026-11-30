# ID One na iPhone'a (id-one-ios)

Aplikacja iOS (Capacitor 8, Swift Package Manager) pokazująca `https://app.silers.pl/one` z natywnym dostępem do mikrofonu. Decyzja ownera 30.11.2026: najpierw TestFlight, potem App Store; owner nie ma Maca, budowanie w chmurze.

## Status (30.11.2026)

- Projekt wygenerowany i poprawiony na Windowsie; **ani razu nie zbudowany** (brak Maca), pierwsza budowa pokaże błędy.
- Konto Apple Developer ownera aktywne. Identyfikator aplikacji: `pl.silers.idone`.
- Brakuje: repo na GitHubie, sekretów, rekordu aplikacji w App Store Connect.

## Budowa

- `.github/workflows/testflight.yml`: ręcznie uruchamiany, Mac GitHuba, podpis automatyczny przez klucz App Store Connect API, wysyłka do TestFlight. Numer budowy = numer uruchomienia.
- Sekrety repo (ustawia owner): `APPLE_TEAM_ID`, `ASC_KEY_ID`, `ASC_ISSUER_ID`, `ASC_KEY_P8`.
- Po zmianie `capacitor.config.json` albo `www/`: `npx cap sync ios`.
- `scripts/przygotuj.py <katalog> <ikona.png>`: opis mikrofonu w Info.plist, tylko pion, ikona 1024 bez przezroczystości (po ponownym `cap add ios`).

## Twarde reguły

- Klucz `.p8` nigdy w repo ani w rozmowie; tylko w sekretach GitHuba.
- `allowNavigation` tylko domeny SILERS.
- Przed zgłoszeniem do App Store: Apple odrzuca aplikacje będące samym opakowaniem strony (wytyczna 4.2), trzeba dodać funkcje natywne i konto testowe dla recenzenta.
- Ikona jest powiększona z 512 px; do App Store potrzebna ostra 1024 px.
