---
blok: A
minuty: 75
tldr:
  - Działanie w zbiorze $A$ to funkcja $A\times A\to A$, więc wynik zawsze musi należeć do $A$.
  - "Hierarchia: grupoid → półgrupa (łączność) → grupa (element neutralny i odwrotne) → grupa abelowa (przemienność)."
  - Permutacje składamy od prawej, $\tau\sigma=\tau\circ\sigma$. Znak liczymy z liczby inwersji.
  - Homomorfizm zachowuje działanie, $f(x\ast y)=f(x)\circ f(y)$. Monomorfizm, epimorfizm i izomorfizm to homomorfizmy będące odpowiednio injekcją, surjekcją i bijekcją.
  - Ciało to pierścień przemienny z jedynką, w którym każdy element różny od zera ma odwrotność. $\mathbb{Z}_n$ jest ciałem wtedy i tylko wtedy, gdy $n$ jest liczbą pierwszą.
---

## Po co to jest

:::intuicja
Liczby dodajemy i mnożymy, funkcje składamy, macierze mnożymy. Za każdym razem mamy zbiór i sposób łączenia dwóch elementów w trzeci. Struktura algebraiczna to właśnie taka para: zbiór i działanie, opisane wyłącznie przez **własności** działania. Jeśli udowodnisz coś dla każdej grupy, masz to od razu dla liczb, permutacji i macierzy odwracalnych.

Na kolokwium z tej części najczęściej trafiają się zadania: „czy to jest grupa?”, „policz złożenie i znak permutacji”, „czy to jest homomorfizm (mono-, epi-, izo-)?”, „czy to jest pierścień lub ciało?”. Każde z nich ma swoją metodę poniżej.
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

Jeśli $e$ jest neutralny, to $a'$ jest elementem **odwrotnym** do $a$, gdy $a\ast a'=a'\ast a=e$. Oznaczamy go $a^{-1}$.
:::

:::uwaga
Element neutralny dla dodawania to $0$, dla mnożenia to $1$, a dla składania funkcji to identyczność $\mathrm{id}(x)=x$. Odejmowanie w $\mathbb{Z}$ nie ma elementu neutralnego. Co prawda $a-0=a$, ale $0-a\neq a$ (dla $a\neq0$).
:::

## Grupoid, półgrupa, grupa

:::def[Grupoid, półgrupa, grupa]{#A-grupa src="W2, slajd 4"}
- **Grupoid** to para $(A,\ast)$, gdzie $A\neq\emptyset$, a $\ast$ jest działaniem w $A$.
- **Półgrupa** to grupoid z działaniem łącznym.
- **Grupa** to półgrupa z elementem neutralnym, w której każdy element ma element odwrotny.
- **Grupa abelowa** (przemienna) to grupa z działaniem przemiennym.
:::

:::przyklad[Klasyfikacja znanych struktur]{#A-p0 src="W2, Przykład 1" weryfikacja=brak}
| struktura | co to jest |
|---|---|
| $(\mathbb{N},-)$ | nie jest nawet grupoidem |
| $(\mathbb{Z},-)$, $(\mathbb{Q},-)$, $(\mathbb{R},-)$ | grupoidy (odejmowanie nie jest łączne) |
| $(\mathbb{N},+)$ | półgrupa (brak elementu neutralnego i odwrotnych) |
| $(\mathbb{N},\cdot)$, $(\mathbb{Z},\cdot)$, $(\mathbb{Q},\cdot)$, $(\mathbb{R},\cdot)$ | półgrupy z elementem neutralnym $1$ |
| $(X^X,\circ)$, czyli funkcje $X\to X$ ze składaniem | półgrupa z elementem neutralnym $\mathrm{id}$ |
| $(\mathbb{Z},+)$, $(\mathbb{Q},+)$, $(\mathbb{R},+)$ | grupy abelowe |
| $(\mathbb{Q}\setminus\{0\},\cdot)$, $(\mathbb{R}\setminus\{0\},\cdot)$ | grupy abelowe |

Dlaczego $(\mathbb{Z},\cdot)$ nie jest grupą? Bo na przykład $2$ nie ma odwrotności w $\mathbb{Z}$, ponieważ $\tfrac12\notin\mathbb{Z}$. A $(\mathbb{R},\cdot)$? Bo $0$ nie ma odwrotności. Dlatego z $\mathbb{R}$ wyrzuca się zero.
:::

:::tw[Jedyność]{#A-jedynosc rodzaj="Stwierdzenie 1" src="W2, slajd 12"}
W dowolnej grupie istnieje **dokładnie jeden** element neutralny, a każdy element ma **dokładnie jeden** element odwrotny.

W każdym grupoidzie istnieje **co najwyżej jeden** element neutralny (Uwaga 1).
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

## Reszty modulo n

:::def[Zbiór $\mathbb{Z}_n$ i działania modulo $n$]{#A-zn src="W2, Przykład 2"}
Dla $n\in\mathbb{N}$ niech $\mathbb{Z}_n:=\{0,1,\dots,n-1\}$. Wtedy

- $a+_n b$ to reszta z dzielenia $a+b$ przez $n$,
- $a\cdot_n b$ to reszta z dzielenia $a\cdot b$ przez $n$.

$(\mathbb{Z}_n,+_n)$ jest **grupą abelową**, a $(\mathbb{Z}_n,\cdot_n)$ jest **półgrupą z elementem neutralnym** $1$.
:::

:::przyklad[Tabelki działań w $\mathbb{Z}_3$]{#A-p2 src="W2, Przykład 3"}
$$
\begin{array}{c|ccc} +_3 & 0 & 1 & 2\\ \hline 0 & 0 & 1 & 2\\ 1 & 1 & 2 & 0\\ 2 & 2 & 0 & 1 \end{array}
\qquad
\begin{array}{c|ccc} \cdot_3 & 0 & 1 & 2\\ \hline 0 & 0 & 0 & 0\\ 1 & 0 & 1 & 2\\ 2 & 0 & 2 & 1 \end{array}
$$

Jak czytać tabelkę: element neutralny to ten, którego wiersz powtarza nagłówek. Dla $+_3$ jest nim $0$, a dla $\cdot_3$ jest nim $1$. Odwrotny do $a$ to element, w którego kolumnie w wierszu $a$ stoi element neutralny. W $(\mathbb{Z}_3,+_3)$ mamy $1^{-1}=2$, bo $1+_3 2=0$. W $(\mathbb{Z}_3,\cdot_3)$ mamy $2^{-1}=2$, bo $2\cdot_3 2=1$.
:::

## Permutacje

:::def[Grupa symetryczna i permutacje]{#A-permutacje src="W2, slajdy 9–10"}
Dla niepustego $X$ zbiór bijekcji $S(X):=\{f\in X^X : f\text{ – bijekcja}\}$ ze składaniem $\circ$ jest grupą, tzw. **grupą symetryczną** zbioru $X$.

Dla $X=\{1,\dots,n\}$ piszemy $S_n$. Jego elementy to **permutacje** $n$-elementowe, zapisywane dwuwierszowo:

$$
\sigma=\begin{pmatrix} 1 & 2 & \cdots & n\\ \sigma(1) & \sigma(2) & \cdots & \sigma(n)\end{pmatrix}.
$$

Składanie nazywamy mnożeniem: $\tau\sigma:=\tau\circ\sigma$, czyli $(\tau\sigma)(i)=\tau(\sigma(i))$.
:::

:::pulapka[Kolejność składania]
W iloczynie $\tau\sigma$ **najpierw działa $\sigma$, potem $\tau$**, tak jak przy złożeniu funkcji $\tau(\sigma(i))$. Czytasz od prawej do lewej. Dla $n\ge 3$ zwykle $\tau\sigma\neq\sigma\tau$, więc grupa $S_n$ nie jest abelowa.
:::

:::metoda[Złożenie i odwrotność permutacji]{#A-metoda-permutacje}
- **$\tau\sigma$:** dla każdego $i$ znajdź $\sigma(i)$ w dolnym wierszu $\sigma$. Potem szukasz tej liczby w górnym wierszu $\tau$ i bierzesz to, co stoi pod nią.
- **$\sigma^{-1}$:** zamień wiersze miejscami i posortuj kolumny według górnego wiersza.
:::

:::przyklad[W $S_3$ kolejność ma znaczenie]{#A-p3}
Niech $\sigma=\begin{pmatrix}1&2&3\\2&3&1\end{pmatrix}$ i $\tau=\begin{pmatrix}1&2&3\\2&1&3\end{pmatrix}$.

- $\sigma\tau$: $1\xrightarrow{\tau}2\xrightarrow{\sigma}3$, $2\xrightarrow{\tau}1\xrightarrow{\sigma}2$, $3\xrightarrow{\tau}3\xrightarrow{\sigma}1$, więc $\sigma\tau=\begin{pmatrix}1&2&3\\3&2&1\end{pmatrix}$.
- $\tau\sigma$: $1\xrightarrow{\sigma}2\xrightarrow{\tau}1$, $2\xrightarrow{\sigma}3\xrightarrow{\tau}3$, $3\xrightarrow{\sigma}1\xrightarrow{\tau}2$, więc $\tau\sigma=\begin{pmatrix}1&2&3\\1&3&2\end{pmatrix}$.
- $\sigma^{-1}=\begin{pmatrix}1&2&3\\3&1&2\end{pmatrix}$, bo $\sigma$ przenosi $3\mapsto1$, $1\mapsto2$ i $2\mapsto3$.

Ponieważ $\sigma\tau\neq\tau\sigma$, grupa $S_3$ nie jest przemienna.
:::

:::def[Inwersja, parzystość, znak]{#A-sgn src="W2, slajdy 9–11"}
Para $(\sigma(i),\sigma(j))$ tworzy **inwersję**, gdy $i<j$ oraz $\sigma(i)>\sigma(j)$. Mówiąc prościej, w dolnym wierszu większa liczba stoi przed mniejszą.

Permutacja jest **parzysta**, gdy liczba inwersji jest parzysta (dla $n=1$ zawsze), a w przeciwnym razie **nieparzysta**.

$$
\operatorname{sgn}\sigma=\begin{cases} 1, & \sigma\text{ parzysta},\\ -1, & \sigma\text{ nieparzysta}.\end{cases}
$$
:::

:::metoda[Liczenie inwersji]{#A-metoda-sgn}
Idź po dolnym wierszu od lewej. Dla każdej liczby policz, ile **mniejszych** od niej stoi **na prawo**. Zsumuj wyniki.
:::

:::przyklad[Znak permutacji z wykładu]{#A-p4 src="W2, Przykład 6"}
$\sigma=\begin{pmatrix}1&2&3&4\\4&3&1&2\end{pmatrix}$. W dolnym wierszu $4,3,1,2$: na prawo od $4$ są trzy mniejsze, od $3$ dwie mniejsze, od $1$ zero. Razem $3+2+0=5$ inwersji, nieparzyście, więc $\operatorname{sgn}\sigma=-1$.
:::

:::tw[Znak iloczynu]{#A-sgn-iloczynu rodzaj="Uzupełnienie" src="nie było na slajdach"}
$\operatorname{sgn}(\tau\sigma)=\operatorname{sgn}\tau\cdot\operatorname{sgn}\sigma$ oraz $\operatorname{sgn}\sigma^{-1}=\operatorname{sgn}\sigma$. Przydaje się do sprawdzania rachunków, na przykład $\operatorname{sgn}(\sigma\tau^2)=\operatorname{sgn}\sigma$.
:::

## Homomorfizmy

:::def[Homomorfizm grupoidów]{#A-homomorfizm src="W2, slajd 13"}
Dla grupoidów $(X,\ast)$ i $(Y,\circ)$ funkcja $f\colon X\to Y$ jest **homomorfizmem**, gdy

$$
f(x\ast y)=f(x)\circ f(y)
$$

dla wszystkich $x,y\in X$.
:::

:::def[Rodzaje homomorfizmów]{#A-rodzaje src="W2, slajd 14"}
Homomorfizm $f$ nazywamy:

- **monomorfizmem**, gdy jest injekcją (różnowartościowy),
- **epimorfizmem**, gdy jest surjekcją („na”),
- **izomorfizmem**, gdy jest bijekcją,
- **endomorfizmem**, gdy $(X,\ast)=(Y,\circ)$,
- **automorfizmem**, gdy jest endomorfizmem i bijekcją.
:::

:::metoda[Jak zbadać, czy $f$ jest homomorfizmem i jakiego rodzaju]{#A-metoda-homomorfizm}
1. Policz $f(x\ast y)$ oraz $f(x)\circ f(y)$ i porównaj (ogólnie albo kontrprzykładem).
2. Szybki test: homomorfizm grup przenosi element neutralny na neutralny, $f(e_X)=e_Y$. Jeśli $f(e_X)\neq e_Y$, to od razu wiesz, że to nie jest homomorfizm.
3. Injekcja: z $f(x)=f(y)$ wynika $x=y$? Kontrprzykład to dwa różne $x$ z tą samą wartością.
4. Surjekcja: czy każde $y\in Y$ ma postać $f(x)$? Kontrprzykład to $y$, którego nikt nie trafia.
:::

:::przyklad[Funkcja $2^x$]{#A-p5 src="W2, Przykład 7"}
$f(x)=2^x$ jest homomorfizmem z $(\mathbb{R},+)$ do $(\mathbb{R}\setminus\{0\},\cdot)$, bo $2^{x+y}=2^x\cdot 2^y$. Jest injekcją, więc to **monomorfizm**. Nie jest epimorfizmem, bo $2^x>0$, więc na przykład $-1$ nie jest wartością.

Nie jest to endomorfizm grupy $(\mathbb{R},+)$. Musiałoby zachodzić $2^{x+y}=2^x+2^y$, a dla $x=y=0$ mamy $1\neq 2$.
:::

:::tw[Epimorfizm przenosi strukturę]{#A-epi-przenosi rodzaj="Stwierdzenie 2" src="W2, slajd 14"}
Jeśli $f\colon(X,\ast)\to(Y,\circ)$ jest epimorfizmem grupoidów, to: gdy $X$ jest półgrupą, grupą lub grupą abelową, to $Y$ też jest odpowiednio półgrupą, grupą lub grupą abelową.
:::

## Pierścienie i ciała

:::def[Pierścień]{#A-pierscien src="W2, slajdy 15–16"}
Trójka $(P,+,\cdot)$, gdzie $P\neq\emptyset$, jest **pierścieniem**, gdy:

- $(P,+)$ jest grupą abelową (jej element neutralny oznaczamy $0$),
- $(P,\cdot)$ jest półgrupą,
- $\cdot$ jest **rozdzielne** względem $+$, czyli $a(b+c)=ab+ac$ i $(b+c)a=ba+ca$.

Pierścień jest **przemienny**, gdy $\cdot$ jest przemienne, i **z jedynką**, gdy $\cdot$ ma element neutralny $1$.
:::

:::def[Ciało]{#A-cialo src="W2, slajd 16"}
Trójka $(K,+,\cdot)$ jest **ciałem**, gdy:

- jest pierścieniem przemiennym z jedynką,
- $K$ ma co najmniej dwa elementy,
- każdy element $K\setminus\{0\}$ ma element odwrotny względem $\cdot$.
:::

:::przyklad[Znane pierścienie i ciała]{#A-p6 src="W2, Przykład 8" weryfikacja=brak}
- $(\mathbb{N},+,\cdot)$ nie jest pierścieniem, bo $(\mathbb{N},+)$ nie jest grupą.
- $(\mathbb{Z},+,\cdot)$ jest pierścieniem przemiennym z jedynką, ale **nie ciałem**, bo $2$ nie ma odwrotności w $\mathbb{Z}$.
- $(\mathbb{Q},+,\cdot)$ i $(\mathbb{R},+,\cdot)$ są ciałami.
:::

:::tw[Kiedy $\mathbb{Z}_n$ jest ciałem]{#A-zn-cialo rodzaj="Stwierdzenie 3" src="W2, slajd 17"}
Dla $n\ge2$ trójka $(\mathbb{Z}_n,+_n,\cdot_n)$ jest pierścieniem przemiennym z jedynką. Jest **ciałem wtedy i tylko wtedy, gdy $n$ jest liczbą pierwszą**.
:::

:::przyklad[$\mathbb{Z}_4$ nie jest ciałem]{#A-p7}
W $\mathbb{Z}_4$ mamy $2\cdot_4 2=0$. Gdyby $2$ miało odwrotność, to $2=2\cdot_4(2\cdot_4 2^{-1})=(2\cdot_4 2)\cdot_4 2^{-1}=0$, co jest sprzecznością. Ogólniej: jeśli $ab=0$ dla $a,b\neq0$ (tzw. dzielniki zera), to nie ma ciała. Patrz własność (ii) niżej.
:::

:::tw[Własności ciał]{#A-cialo-wlasnosci rodzaj="Stwierdzenie 4" src="W2, slajdy 18–19"}
W ciele $(K,+,\cdot)$:

1. $a\cdot0=0\cdot a=0$,
2. $a\cdot b=0\implies a=0\ \lor\ b=0$,
3. $(a\cdot b)^{-1}=b^{-1}\cdot a^{-1}=a^{-1}\cdot b^{-1}$ dla $a,b\neq0$,
4. $1\neq0$.

(1) zachodzi w każdym pierścieniu, a pierwsza równość z (3) w każdej grupie (Uwaga 2). Ponadto $(K\setminus\{0\},\cdot)$ jest grupą abelową (Stwierdzenie 5).
:::

:::def[Homomorfizm struktur z dwoma działaniami]{#A-homomorfizm-struktur src="W2, slajd 20"}
Dla struktur $(X,+,\cdot)$ i $(Y,\ast,\circ)$ funkcja $f\colon X\to Y$ jest homomorfizmem, gdy zachowuje **oba** działania: $f(x+y)=f(x)\ast f(y)$ i $f(x\cdot y)=f(x)\circ f(y)$. Rodzaje (mono-, epi-, izo-, endo-, auto-) definiuje się tak samo jak wcześniej.
:::

:::metoda[Jak sprawdzić, czy coś jest pierścieniem albo ciałem]{#A-metoda-cialo}
1. $(P,+)$: grupa abelowa? (metoda wyżej)
2. $(P,\cdot)$: działanie (wynik w $P$!) i łączność.
3. Rozdzielność $\cdot$ względem $+$ z obu stron (jeśli $\cdot$ jest przemienne, wystarczy jedna).
4. Ciało: przemienność $\cdot$, jedynka, $1\neq0$ i odwrotność **w $P$** dla każdego $a\neq0$.

Najczęstszy powód, dla którego coś nie jest ciałem, to odwrotność, która wypada poza zbiór (jak $\tfrac12\notin\mathbb{Z}$), albo dzielniki zera.
:::

## Zadania

Zadania 1–10 to warianty zadań z list 1–2. Najpierw rozwiąż je sam, a dopiero potem odsłoń wynik. Same listy rób na ćwiczeniach, bo aktywność się liczy.

::::zadanie{#A-z1 poziom=1 lista="Lista 1, zad. 2b"}
Czy $(\mathbb{Z},\ast)$, gdzie $a\ast b=a+b-5$, jest grupą? Jeśli tak, to czy abelową?

:::wskazowka
Postępuj dokładnie jak w przykładzie z grupą $(\mathbb{Q},\star)$.
:::

:::wynik
Tak, to grupa abelowa: $e=5$, $a^{-1}=10-a$.
:::

:::rozwiazanie
1. $a+b-5\in\mathbb{Z}$, więc to jest działanie.
2. $(a\ast b)\ast c=a+b+c-10=a\ast(b\ast c)$, więc działanie jest łączne.
3. $a+e-5=a\iff e=5\in\mathbb{Z}$.
4. $a+a'-5=5\iff a'=10-a\in\mathbb{Z}$.
5. $a+b-5=b+a-5$, więc działanie jest przemienne.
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

::::zadanie{#A-z3 poziom=2 lista="Lista 1, zad. 2"}
Czy $(\mathbb{R}\setminus\{0\},\ast)$, gdzie $a\ast b=2ab$, jest grupą abelową?

:::wynik
Tak: $e=\tfrac12$, $a^{-1}=\tfrac{1}{4a}$.
:::

:::rozwiazanie
1. Dla $a,b\neq0$ mamy $2ab\neq0$, więc to jest działanie.
2. $(a\ast b)\ast c=2(2ab)c=4abc$ oraz $a\ast(b\ast c)=2a(2bc)=4abc$, więc działanie jest łączne.
3. $2ae=a\iff e=\tfrac12$ (dzielimy przez $a\neq0$), a $\tfrac12\neq0$.
4. $2aa'=\tfrac12\iff a'=\tfrac1{4a}$, co jest różne od zera.
5. $2ab=2ba$, więc działanie jest przemienne.
:::
::::

::::zadanie{#A-z4 poziom=1 lista="Lista 1, zad. 1"}
Wyznacz elementy odwrotne wszystkich elementów grupy $(\mathbb{Z}_5\setminus\{0\},\cdot_5)$.

:::wynik
$1^{-1}=1$, $2^{-1}=3$, $3^{-1}=2$, $4^{-1}=4$.
:::

:::rozwiazanie
Szukamy $a'$ takiego, że $a\cdot a'$ daje resztę $1$ z dzielenia przez $5$: $2\cdot3=6\equiv1$, a $4\cdot4=16\equiv1$.
:::
::::

::::zadanie{#A-z5 poziom=2 lista="Lista 1, zad. 4"}
Dla $\sigma=\begin{pmatrix}1&2&3&4&5\\2&5&4&1&3\end{pmatrix}$ i $\tau=\begin{pmatrix}1&2&3&4&5\\3&1&2&5&4\end{pmatrix}$ wyznacz $\sigma\tau$, $\sigma^{-1}$ oraz znaki $\sigma$, $\tau$ i $\sigma\tau$.

:::wynik
$\sigma\tau=\begin{pmatrix}1&2&3&4&5\\4&2&5&3&1\end{pmatrix}$, $\sigma^{-1}=\begin{pmatrix}1&2&3&4&5\\4&1&5&3&2\end{pmatrix}$, $\operatorname{sgn}\sigma=1$, $\operatorname{sgn}\tau=-1$, $\operatorname{sgn}\sigma\tau=-1$.
:::

:::rozwiazanie
- $\sigma\tau(i)=\sigma(\tau(i))$: $1\to3\to4$, $2\to1\to2$, $3\to2\to5$, $4\to5\to3$, $5\to4\to1$.
- $\sigma^{-1}$: z $\sigma$ odczytujemy $2\mapsto1$, $5\mapsto2$, $4\mapsto3$, $1\mapsto4$, $3\mapsto5$ i sortujemy.
- Inwersje $\sigma$ (dolny wiersz $2,5,4,1,3$): $1+3+2+0=6$, więc $\operatorname{sgn}\sigma=1$.
- Inwersje $\tau$ ($3,1,2,5,4$): $2+0+0+1=3$, więc $\operatorname{sgn}\tau=-1$.
- Inwersje $\sigma\tau$ ($4,2,5,3,1$): $3+1+2+1=7$, więc $\operatorname{sgn}\sigma\tau=-1$. Zgadza się z $\operatorname{sgn}\sigma\cdot\operatorname{sgn}\tau$.
:::
::::

::::zadanie{#A-z6 poziom=1 lista="Lista 1, zad. 5"}
Zbadaj, czy podane funkcje są endomorfizmami grupy $(\mathbb{Z},+)$, a jeśli tak, to czy są mono-, epi- lub automorfizmami: (a) $f(x)=3x$, (b) $g(x)=x+1$.

:::wynik
(a) Endomorfizm i monomorfizm, ale nie epimorfizm, więc nie automorfizm. (b) To nie jest homomorfizm.
:::

:::rozwiazanie
(a) $f(x+y)=3x+3y=f(x)+f(y)$. Z $3x=3y$ wynika $x=y$, więc $f$ jest injekcją. Liczba $1$ nie jest postaci $3x$ dla $x\in\mathbb{Z}$, więc $f$ nie jest surjekcją.

(b) $g(0)=1\neq0$, a homomorfizm grup musi przenosić $0$ na $0$. Wprost: $g(0+0)=1\neq2=g(0)+g(0)$.
:::
::::

::::zadanie{#A-z7 poziom=2 lista="Lista 1, zad. 6"}
Czy $f\colon(\mathbb{Z}_4,+_4)\to(\{-1,1\},\cdot)$, $f(k)=(-1)^k$, jest homomorfizmem? Jeśli tak, to jakiego rodzaju?

:::wynik
Tak. To epimorfizm, ale nie monomorfizm (bo $f(0)=f(2)$), więc nie izomorfizm.
:::

:::rozwiazanie
$a+_4 b$ to $a+b$ albo $a+b-4$. W obu przypadkach liczba ma tę samą parzystość co $a+b$, więc $f(a+_4 b)=(-1)^{a+b}=(-1)^a(-1)^b=f(a)f(b)$. Wartości $1$ i $-1$ są przyjmowane ($f(0)=1$, $f(1)=-1$), więc $f$ jest surjekcją. Nie jest injekcją, bo $f(0)=f(2)=1$.
:::
::::

::::zadanie{#A-z8 poziom=2 lista="Lista 2, zad. 1"}
W $\mathbb{Z}$ określamy $a\oplus b=a+b-1$ oraz $a\odot b=a+b-ab$. Czy $\odot$ jest rozdzielne względem $\oplus$? Czy $\oplus$ jest rozdzielne względem $\odot$?

:::wynik
$\odot$ jest rozdzielne względem $\oplus$, a $\oplus$ nie jest rozdzielne względem $\odot$.
:::

:::rozwiazanie
$$
\begin{aligned}
&a\odot(b\oplus c)\\
&\quad=a+(b+c-1)-a(b+c-1)\\
&\quad=2a+b+c-ab-ac-1,\\[6pt]
&(a\odot b)\oplus(a\odot c)\\
&\quad=(a+b-ab)+(a+c-ac)-1\\
&\quad=2a+b+c-ab-ac-1.
\end{aligned}
$$

Wyniki są równe. Działanie $\odot$ jest przemienne, więc rozdzielność z drugiej strony też zachodzi.

W drugą stronę wystarczy kontrprzykład $a=b=c=0$:

$$
\begin{aligned}
a\oplus(b\odot c)&=0\oplus0=-1,\\
(a\oplus b)\odot(a\oplus c)&=(-1)\odot(-1)=-3.
\end{aligned}
$$
:::
::::

::::zadanie{#A-z9 poziom=3 lista="Lista 2, zad. 2"}
Czy $\left(\{a+b\sqrt2 : a,b\in\mathbb{Q}\},+,\cdot\right)$ jest ciałem? Co się zmieni, jeśli $\mathbb{Q}$ zastąpimy przez $\mathbb{Z}$?

:::wskazowka
Iloczyn $(a+b\sqrt2)(c+d\sqrt2)$ wymnóż i pogrupuj. Odwrotność policz, mnożąc licznik i mianownik przez $a-b\sqrt2$.
:::

:::wynik
Dla $\mathbb{Q}$ to jest ciało: $\left(a+b\sqrt2\right)^{-1}=\dfrac{a}{a^2-2b^2}-\dfrac{b}{a^2-2b^2}\sqrt2$. Dla $\mathbb{Z}$ to tylko pierścień przemienny z jedynką, bo na przykład $2$ nie ma odwrotności.
:::

:::rozwiazanie
Działania „dziedziczymy” z $\mathbb{R}$, więc łączność, przemienność i rozdzielność są za darmo. Trzeba tylko pokazać, że wyniki zostają w zbiorze:

$$
\begin{aligned}
&(a+b\sqrt2)+(c+d\sqrt2)\\
&\quad=(a+c)+(b+d)\sqrt2,
\end{aligned}
$$
$$
\begin{aligned}
&(a+b\sqrt2)(c+d\sqrt2)\\
&\quad=(ac+2bd)+(ad+bc)\sqrt2.
\end{aligned}
$$

Zero to $0+0\sqrt2$, jedynka to $1+0\sqrt2$, a liczba przeciwna to $-a-b\sqrt2$. Odwrotność:

$$
\frac{1}{a+b\sqrt2}=\frac{a-b\sqrt2}{a^2-2b^2}.
$$

Mianownik jest różny od zera dla $(a,b)\neq(0,0)$. Gdyby $a^2=2b^2$ przy $b\neq0$, to $\sqrt2=|a/b|\in\mathbb{Q}$, a to jest sprzeczność.

Dla $\mathbb{Z}$: odwrotność $2=2+0\sqrt2$ to $\tfrac12$, która nie jest postaci $a+b\sqrt2$ z $a,b\in\mathbb{Z}$.
:::
::::

::::zadanie{#A-z10 poziom=1}
Czy $(\mathbb{Z}_6,+_6,\cdot_6)$ jest ciałem? Wskaż konkretny powód.

:::wynik
Nie: $2\cdot_6 3=0$, chociaż $2\neq0$ i $3\neq0$ (a $6$ nie jest liczbą pierwszą).
:::

:::rozwiazanie
W ciele z $ab=0$ wynika $a=0$ lub $b=0$ (Stwierdzenie 4, punkt 2). W $\mathbb{Z}_6$ mamy $2\cdot_6 3=0$, więc to nie jest ciało. To zgadza się ze Stwierdzeniem 3, bo $6$ nie jest liczbą pierwszą.
:::
::::
