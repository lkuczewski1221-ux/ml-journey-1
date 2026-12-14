# Learning Log - Moja Podróż Python / AI/ML

Ten plik pomaga nam pamiętać na czym skończyliśmy, szczególnie przy długich przerwach lub gdy kontekst czatu się skraca.

---

## 2026-06-?? - Sesja reorganizacyjna + start Dnia 3

**Co zrobiliśmy:**
- Zorganizowaliśmy folder `ml-journey-1` w czytelną strukturę:
  - `python_fundamentals/` (dzień po dniu)
  - `mini_projects/`
  - `experiments/` (zaawansowane rzeczy na później)
  - `playground/`
- Zaktualizowaliśmy README z nową strukturą folderów
- Usunęliśmy stary folder `ml-journey`
- Zrobiliśmy commit + push na GitHub (`refactor: reorganize folder structure for structured Python learning`)
- Potwierdziliśmy, że repo na GitHubie jest aktualne

**Aktualny stan nauki:**
- Dzień 1 i Dzień 2 — ukończone
- **Dzień 3 - Struktury Danych** — w toku
- Plik: `python_fundamentals/day03_data_structures.py`
- Zadania: 4 puste ćwiczenia (listy, krotki, słowniki, zbiory)

**Następny krok:**
- Rozwiązać ćwiczenia z Dnia 3 (struktury danych) w sposób świadomy
- Po ukończeniu Dnia 3 — zaktualizować README i dodać wpis do tego logu

**Notatki / uwagi:**
- Użytkownik chce iść strukturalnie według planu z README, bez skakania do zaawansowanych rzeczy (PyTorch itd.).
- Używamy tego logu + README jako głównej pamięci przy problemach z kontekstem czatu.

---

## 2026-06-09 - Ukończenie Dnia 3 – Struktury Danych

**Co zrobiliśmy:**
- Rozwiązaliśmy wszystkie 4 zadania z `day03_data_structures.py`:
  1. Listy – stworzenie listy `epoki_treningowe` + użycie `len()` i indeksowania
  2. Krotki – stworzenie krotki z współrzędnymi GPS + demonstracja, że są niemodyfikowalne (brak `.append()`)
  3. Słowniki – stworzenie słownika `moj_komputer` i dostęp do wartości po kluczu
  4. Zbiory – konwersja list na sety + użycie operatora `|` do uzyskania unikalnych słów z dwóch tekstów
- Omówiliśmy praktyczne zastosowania każdej struktury, szczególnie w kontekście ML (hiperparametry, zbieranie lossów, unikalne tagi/słowa, niemutowalne dane jak wymiary)
- Ćwiczyliśmy wzorzec `pusta_lista + .append()` w pętlach

**Aktualny stan nauki:**
- Dzień 1, Dzień 2 i **Dzień 3 – Struktury Danych** — ukończone
- Plik: `python_fundamentals/day03_data_structures.py` — wszystkie zadania rozwiązane
- Folder jest dobrze zorganizowany, dokumentacja (README + learning_log) jest aktualna

**Następny krok:**
- Przejść do Dnia 4 – Pętle i Warunki (if, for, while)
- Po zakończeniu Dnia 4 zaktualizować ten log i README

**Notatki:**
- Użytkownik szybko przyswaja materiał i chce iść dalej strukturalnie.
- Dobrze rozumie różnice między listami, krotkami, słownikami i zbiorami.

---

## 2026-06-09 - Start Dnia 4 – Pętle i Warunki

**Co zrobiliśmy:**
- Stworzyliśmy plik `python_fundamentals/day04_loops_and_conditions.py`
- Omówiliśmy i uruchomiliśmy przykłady:
  - Warunki if / elif / else (w tym prosty early stopping)
  - Pętla for + range + enumerate
  - Pętla while + break
- Rozwiązaliśmy 4 zadania w pliku (warunki, for, while, połączenie warunków + pętli z early stopping)

**Aktualny stan:**
- Dzień 4 w toku
- Plik: `python_fundamentals/day04_loops_and_conditions.py`

**Następny krok:**
- Przejść przez zadania razem lub omówić konkretne części (warunki / pętle)

---

## 2026-12-14 - Sprawdzenie Dnia 4 w folderze Downloads

**Gdzie pracujemy:** `/Users/l1221/Downloads/ml-journey-1` (repo na `main`, commit `m6`). Rozwiązań z Dnia 4 nie nadpisujemy.

**Co zrobiliśmy:**
- Uruchomiliśmy `python_fundamentals/day04_loops_and_conditions.py` i porównaliśmy zadania z poleceniem w pliku.
- Do tego folderu doszły pliki z sesji: `python_fundamentals/day05_functions.py` i `python_fundamentals/review_01_dni_1_4.py`.

**Wynik Dnia 4:**
- Zadanie 1 — dobrze. `0.08 < 0.1` i `15 < 20`, więc „Trening można zakończyć wcześniej”.
- Zadanie 2 — pętla `for` + `enumerate` i format linii są dobre. Lista ma 11 wartości (0.65 … 1.0), a polecenie prosiło o 5.
- Zadanie 3 — dobrze. Po 7 epokach loss = 0.1992, wypis „Wykonano 7 epok.”
- Zadanie 4 — konstrukcja (`for`, dopisanie do listy, `break`) jest dobra. Liczby nie są z polecenia: `range(1, 15)` zamiast `range(1, 11)`, `1.3 / epoka` zamiast `1.0 / epoka`, próg `0.11` zamiast `0.15`. Stop wychodzi na epoce 12.
- W przykładzie pętli while nagłówek mówi „odejmujemy 0.2 aż poniżej 0.3”, a kod odejmuje 0.12 i kręci się, dopóki `loss > 0.28`.

**Aktualny stan:**
- Dni 1–3 ukończone
- Dzień 4 sprawdzony, zadanie 4 do poprawki, jeśli ma iść dokładnie według polecenia
- Powtórka dni 1–4 czeka na rozwiązania w `review_01_dni_1_4.py`
- Dzień 5 jest w folderze, zadań nie ruszamy przed powtórką

**Następny krok:**
- Rozwiązać 8 zadań powtórki, potem „sprawdź”

---

## 2026-12-14 - Opisy Dnia 4 dopasowane do rozwiązań

**Co zrobiliśmy:**
- Zostawiliśmy kod zadań. Zmieniliśmy tylko opisy, żeby mówiły to samo co rozwiązania w `day04_loops_and_conditions.py`:
  - przykład while: odjąć 0.12, dopóki `loss > 0.28`
  - zadanie 2: 11 dokładności od 0.65 do 1.0 i linia „Wynik ML:”
  - zadanie 4: `range(1, 15)`, loss = `1.3 / epoka`, próg `0.11`, wypis każdej epoki i najmniejszego loss
- README oznacza Dzień 4 jako ukończony, bez uwag o rozjeździe opisu i kodu.

**Aktualny stan:**
- Dni 1–4 ukończone, opisy Dnia 4 zgodne z kodem
- Powtórka dni 1–4 czeka na rozwiązania
- Dzień 5 jest w folderze, zadań nie ruszamy przed powtórką

**Następny krok:**
- Rozwiązać `python_fundamentals/review_01_dni_1_4.py`

---

## Szablon wpisu na przyszłość

```
## YYYY-MM-DD - Krótki tytuł sesji

**Co zrobiliśmy:**
- ...

**Aktualny stan:**
- Dzień X - Temat
- Co zostało do zrobienia

**Następny krok:**
- ...

**Notatki:**
- ...
```
