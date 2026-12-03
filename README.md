# agh.bstrama.com

Strona główna jest pod `/`, kurs i testy BHP pod `/bhp`, a kurs algebry z fiszkami Anki pod `/algebra` (szczegóły: [algebra/README.md](algebra/README.md)).

Astro + pnpm + Cloudflare Workers Static Assets. Interakcje w zwykłym JavaScripcie. Bez Reacta i bazy danych.

12 krótkich lekcji z TL;DR, 180 pytań jednokrotnego wyboru i 9 testów po 20 pytań. Każdy z trzech poziomów ma trzy zestawy. Po odpowiedzi od razu pojawia się ocena i wyjaśnienie.

## Lokalnie

Wymagane Node.js 22.23.4 lub nowsze oraz pnpm 11.25.0.

```sh
pnpm install --frozen-lockfile
pnpm dev
```

## Sprawdzenie

```sh
pnpm test
pnpm deploy:check
```

`test` sprawdza pytania, podział zestawów, ocenianie, blokadę zmiany odpowiedzi, wyniki i zapis postępu. `deploy:check` buduje Astro i sprawdza konfigurację Wranglera bez publikowania.

Podgląd gotowego buildu: `pnpm build && pnpm preview`. Podgląd w lokalnym środowisku Workers: `pnpm preview:worker`.

## Wdrożenie na agh.bstrama.com

`wrangler.jsonc` zawiera nazwę Workera `agh-bhp` i domenę `agh.bstrama.com`. Strefa `bstrama.com` musi być aktywna na Twoim koncie Cloudflare. Jeśli subdomena jest już zajęta, sprawdź jej istniejące rekordy przed wdrożeniem.

```sh
pnpm exec wrangler login
pnpm deploy
```

Wrangler opublikuje pliki z `dist/` i skonfiguruje Custom Domain z certyfikatem. Jeśli chcesz najpierw sprawdzić stronę tylko na `workers.dev`, usuń `routes` z `wrangler.jsonc` przed uruchomieniem `pnpm deploy`.

W CI ustaw `CLOUDFLARE_ACCOUNT_ID` oraz `CLOUDFLARE_API_TOKEN` jako sekrety, a następnie uruchom `pnpm install --frozen-lockfile` i `pnpm deploy`.

## Pliki

- `src/pages/index.astro` – strona główna ze zbiorem materiałów.
- `src/pages/bhp.astro` – kurs i testy BHP.
- `src/scripts/app.js` – kurs, testy, ocenianie i localStorage.
- `src/styles/global.css` – minimalistyczny, responsywny wygląd.
- `content/*.json` – lekcje, pytania, odpowiedzi i źródła.
- `src/data/course.js` – połączenie materiałów i przypisanie źródeł.
- `public/wyklad.pdf` – dostarczony wykład AGH.
- `wrangler.jsonc` – konfiguracja Cloudflare Workers.
- `audit/report.json` – indywidualny audyt 180 pytań i 12 lekcji oraz wyniki przeglądów całości.

Astro buduje pliki statyczne. Adapter `@astrojs/cloudflare` nie jest potrzebny przy tym sposobie wdrożenia. Build nie uruchamia Pythona ani nie edytuje ręcznie `dist/`. Talię Anki algebry (`public/algebra/Algebra.apkg`) buduje się osobno przez `pnpm algebra:deck` i commituje razem z kartami, a `pnpm test` sprawdza, czy jest aktualna.

Postęp zapisuje się w localStorage pod kluczem `bhp-jutro-v2`. Po audycie pytań przenoszone są oznaczenia ukończonych lekcji. Dawne odpowiedzi i wyniki pozostają pod kluczem `bhp-jutro-v1`; nie są przypisywane do zmienionych pytań. Przeglądarka przechowuje dane osobno dla każdej domeny.

Pytania są ćwiczeniowe, opracowane na podstawie materiału i wskazanych źródeł. Nie są rzeczywistym kolokwium prowadzącego.

Dokumentacja: [Astro na Cloudflare](https://docs.astro.build/en/guides/deploy/cloudflare/), [Custom Domains](https://developers.cloudflare.com/workers/configuration/routing/custom-domains/).
