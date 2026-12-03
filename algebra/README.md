# Algebra: lekcje, zadania i fiszki

Kurs algebry dla MTM (AGH) pod `/algebra` oraz talia Anki budowana z tych samych źródeł.

## Pliki

- `bloki.json` – lista bloków (0, A–H, X): slug, tytuł, kolokwium, wykłady, listy. Jedno źródło prawdy dla strony i talii.
- `lekcje/<slug>.md` – lekcje w Markdownie. Wzory `$…$` i `$$…$$` (KaTeX).
- `karty/<blok>_<nazwa>.yaml` – fiszki. Wzory `\( \)` i `\[ \]` (MathJax w Anki, KaTeX na stronie).
- `weryfikacja/<blok>.py` – sympy: każdy przykład i każde zadanie z lekcji ma funkcję `check_<id>`.
- `tools/` – linter, budowanie talii, podglądy. Wymagania: `pip install -r algebra/tools/requirements.txt`.

## Polecenia

```sh
pnpm algebra:lint    # karty + lekcje: LaTeX (KaTeX i MathJax), bloki, ID, weryfikacje sympy
pnpm algebra:deck    # public/algebra/Algebra.apkg + deck.json
pnpm algebra:check   # build ze szkicami, test stron, zrzuty 390 px i 1100 px (algebra/out/site)
python3 algebra/tools/preview.py karty/A_struktury.yaml   # zrzuty kart jak w Anki (algebra/out/preview)
```

`pnpm test` sprawdza między innymi, czy `Algebra.apkg` jest zbudowana z aktualnych kart.

## Lekcja

Frontmatter: `blok`, `minuty`, `tldr` (2–6 punktów), opcjonalnie `szkic: true`. Szkic widać tylko w `pnpm dev` albo przy `ALGEBRA_SZKICE=1`.

Bloki:

```md
:::def[Grupa]{#A-grupa src="W2, slajd 4"}
…
:::

:::tw[Kroneckera-Capellego]{rodzaj="Twierdzenie 1" src="W9"}
:::intuicja / :::uwaga / :::pulapka / :::metoda

:::przyklad[Tytuł]{#A-p1 src="W2, Przykład 4"}
rozwiązanie widoczne
:::

::::zadanie{#A-z1 poziom=1 lista="Lista 1, zad. 2b"}
Treść.

:::wskazowka
:::
:::wynik
:::
:::rozwiazanie
:::
::::
```

`::::zadanie` ma cztery dwukropki, bo zawiera bloki w środku. Przykład i zadanie muszą mieć `id` w postaci `<blok>-…` oraz weryfikację (albo atrybut `weryfikacja=brak`, np. przy dowodach).

## Fiszka

```yaml
- id: A.grupa.def            # nigdy nie zmieniać po publikacji (stabilny GUID w Anki)
  typ: definicja             # definicja | twierdzenie | metoda | rachunek | pulapka
  pytanie: |                 # albo `tekst:` z lukami {{c1::…}}
    …
  odpowiedz: |
    …
  dodatkowo: |               # opcjonalnie
  zrodlo: |
    Wykład 2, slajd 4
  kotwica: A-grupa           # opcjonalnie: id bloku w lekcji (link z karty)
  tagi: [wyklad::02, lista::01, kol::1]
  weryfikacja: |             # obowiązkowo dla typu rachunek
    assert …
```

## Zasady

- Każde pole tekstowe w YAML zapisuj jako blok `|`.
- Luka obejmuje cały wzór albo sam tekst. Wewnątrz luki nie może być `}}`.
- Na telefonie mieści się około 358 px treści. Długie wzory łam przez `aligned`, a w jednej linii tekstu stosuj macierze najwyżej 4×4.
- Wzór wyświetlany zawsze w trzech liniach: `$$` / wzór / `$$`. Jednoliniowe `$$…$$` renderuje się jak wzór w tekście.
- Rachunek dłuższy niż pół linii zapisuj jako `$$\begin{aligned}…\end{aligned}$$` i każde „=” przenoś do nowej linii (`&\quad=`). Długie wzory w tekście łamią się na telefonie w połowie wyrażenia.
- Notacja jak na wykładzie: `\operatorname{rz}`, `\operatorname{lin}`, $X(K)$, $M_{m\times n}(K)$, $D_{ij}$, $\arg z\in[0,2\pi)$.
- Zadania w lekcjach to własne warianty zadań z list, a nie gotowe rozwiązania list.
