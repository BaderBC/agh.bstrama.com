---
blok: A
minuty: 60
szkic: true
tldr:
  - Działanie w zbiorze $A$ to funkcja $A\times A\to A$, więc wynik zawsze musi należeć do $A$.
  - Grupa to działanie łączne, element neutralny i element odwrotny do każdego elementu. Grupa abelowa jest dodatkowo przemienna.
  - Żeby sprawdzić, czy coś jest grupą, przechodzisz te same 5 kroków (metoda niżej).
---

## Po co to jest

:::intuicja
Liczby dodajemy i mnożymy, funkcje składamy, macierze mnożymy. Za każdym razem mamy zbiór i sposób łączenia dwóch elementów w trzeci. Struktura algebraiczna to właśnie taka para: zbiór i działanie, opisane wyłącznie przez **własności** działania. Jeśli udowodnisz coś dla każdej grupy, masz to od razu dla liczb, permutacji i macierzy odwracalnych.
:::

## Działania i ich własności

:::def[Działanie wewnętrzne]{#A-dzialanie src="W2, slajd 2"}
Działaniem wewnętrznym w niepustym zbiorze $A$ nazywamy każdą funkcję $\ast\colon A\times A\to A$. Zamiast $\ast(a,b)$ piszemy $a\ast b$.
:::

:::pulapka[Wynik musi należeć do $A$]
Odejmowanie **nie jest** działaniem w $\mathbb{N}$, bo $1-2=-1\notin\mathbb{N}$. W $\mathbb{Z}$, $\mathbb{Q}$ i $\mathbb{R}$ odejmowanie już jest działaniem.
:::

:::def[Przemienność i łączność]{#A-wlasnosci src="W2, slajd 2"}
Działanie $\ast$ w zbiorze $A$ jest:

- **przemienne**, gdy $a\ast b=b\ast a$ dla wszystkich $a,b\in A$,
- **łączne**, gdy $(a\ast b)\ast c=a\ast(b\ast c)$ dla wszystkich $a,b,c\in A$.
:::

:::def[Element neutralny i odwrotny]{#A-neutralny src="W2, slajd 3"}
Element $e\in A$ jest **neutralny** dla $\ast$, gdy $a\ast e=e\ast a=a$ dla każdego $a\in A$.

Jeśli $e$ jest neutralny, to element $a'$ jest **odwrotny** do $a$, gdy $a\ast a'=a'\ast a=e$. Oznaczamy go $a^{-1}$.
:::

## Grupy

:::def[Grupoid, półgrupa, grupa]{#A-grupa src="W2, slajd 4"}
- **Grupoid** to para $(A,\ast)$, gdzie $A\neq\emptyset$, a $\ast$ jest działaniem w $A$.
- **Półgrupa** to grupoid z działaniem łącznym.
- **Grupa** to półgrupa z elementem neutralnym, w której każdy element ma element odwrotny.
- **Grupa abelowa** (przemienna) to grupa z działaniem przemiennym.
:::

:::tw[Jedyność]{rodzaj="Stwierdzenie 1" src="W2, slajd 12"}
W dowolnej grupie istnieje **dokładnie jeden** element neutralny, a każdy element ma **dokładnie jeden** element odwrotny.
:::

:::metoda[Jak sprawdzić, czy $(G,\ast)$ jest grupą]{#A-metoda-grupa}
1. **Działanie:** czy $a\ast b\in G$ dla wszystkich $a,b\in G$?
2. **Łączność:** policz ogólnie $(a\ast b)\ast c$ i $a\ast(b\ast c)$, a potem porównaj.
3. **Element neutralny:** rozwiąż $a\ast e=a$ względem $e$. Sprawdź, że $e\in G$ i że też $e\ast a=a$.
4. **Elementy odwrotne:** rozwiąż $a\ast a'=e$ względem $a'$. Sprawdź, że $a'\in G$ dla **każdego** $a$.
5. **Abelowa?** Sprawdź, czy $a\ast b=b\ast a$.

Gdy któryś krok zawiedzie, wskaż **konkretny** kontrprzykład. To wystarczy jako dowód, że to nie jest grupa.
:::

:::przyklad[$(\mathbb{Q},\star)$, gdzie $a\star b=a+b-3$]{#A-p1 src="W2, Przykład 4"}
1. $a+b-3\in\mathbb{Q}$, więc to jest działanie w $\mathbb{Q}$.
2. $(a\star b)\star c=(a+b-3)+c-3=a+b+c-6$ oraz $a\star(b\star c)=a+(b+c-3)-3=a+b+c-6$. Wyniki są równe, więc działanie jest łączne.
3. $a\star e=a \iff a+e-3=a \iff e=3$. Mamy $3\in\mathbb{Q}$ i $3\star a=a$.
4. $a\star a'=3 \iff a+a'-3=3 \iff a'=6-a\in\mathbb{Q}$.
5. $a\star b=a+b-3=b\star a$.

Zatem $(\mathbb{Q},\star)$ jest **grupą abelową**, w której $e=3$ i $a^{-1}=6-a$.
:::

## Zadania

::::zadanie{#A-z1 poziom=1 lista="Lista 1, zad. 2b"}
Czy $(\mathbb{Z},\ast)$, gdzie $a\ast b=a+b-5$, jest grupą? Jeśli tak, to czy abelową?

:::wskazowka
Postępuj dokładnie jak w przykładzie 1.
:::

:::wynik
Tak, to grupa abelowa: $e=5$, $a^{-1}=10-a$.
:::

:::rozwiazanie
1. $a+b-5\in\mathbb{Z}$, więc to jest działanie.
2. Działanie jest łączne, bo $(a\ast b)\ast c=a+b+c-10=a\ast(b\ast c)$.
3. $a+e-5=a\iff e=5\in\mathbb{Z}$.
4. $a+a'-5=5\iff a'=10-a\in\mathbb{Z}$.
5. Działanie jest przemienne, bo $a+b-5=b+a-5$.
:::
::::

::::zadanie{#A-z2 poziom=2}
Czy $(\mathbb{N},\ast)$, gdzie $a\ast b=a+b-1$, jest grupą? ($\mathbb{N}=\{1,2,3,\dots\}$)

:::wynik
Nie. Element neutralny $e=1$ istnieje, ale na przykład $2$ nie ma elementu odwrotnego w $\mathbb{N}$.
:::

:::rozwiazanie
To jest działanie, bo $a+b-1\ge 1$. Jest łączne, bo $(a\ast b)\ast c=a+b+c-2=a\ast(b\ast c)$. Element neutralny to $e=1$, bo $a+e-1=a$. Odwrotny do $a$ musiałby spełniać $a+a'-1=1$, czyli $a'=2-a$. Dla $a=2$ daje to $a'=0\notin\mathbb{N}$, więc **to nie jest grupa** (tylko półgrupa z elementem neutralnym).
:::
::::
