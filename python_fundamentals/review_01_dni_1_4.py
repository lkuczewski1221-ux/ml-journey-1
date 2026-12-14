# ============================================
# POWTÓRKA 1 — DNI 1–4
# Zmienne, tekst, struktury, warunki, pętle
# ============================================
# Rozwiąż sam. Nie zaglądaj do gotowych rozwiązań z day03 i day04.
# Pod każdym zadaniem jest miejsce na kod i oczekiwany wydruk.
# Jak skończysz, napisz „sprawdź”.

print("=== POWTÓRKA: DNI 1–4 ===\n")

# ------------------------------------------
# ZADANIE 1 — //, %, f-string
# ------------------------------------------
print("=== ZADANIE 1 ===")
print("""
Masz 250 próbek i batch_size = 32.
Policz, ile jest pełnych batchy (dzielenie całkowite)
i ile próbek zostaje (reszta).
Wypisz jedną linijkę f-stringiem, dokładnie w tej postaci:

Pełne batche: 7, reszta: 26
""")

# Twój kod tutaj:


print()

# ------------------------------------------
# ZADANIE 2 — and oraz porównania
# ------------------------------------------
print("=== ZADANIE 2 ===")
print("""
Dane:
    epoka = 12
    max_epok = 12
    loss = 0.2
    prog = 0.15

Trening ma iść dalej tylko wtedy, gdy loss jest ściśle większy niż prog
ORAZ epoka jest ściśle mniejsza niż max_epok.
Wypisz dokładnie:

Kontynuować trening: False
""")

# Twój kod tutaj:


print()

# ------------------------------------------
# ZADANIE 3 — tekst: upper i replace
# ------------------------------------------
print("=== ZADANIE 3 ===")
print("""
model = "gemma-3"
Wypisz dwie linijki:
1. nazwę wielkimi literami
2. nazwę, w której "gemma" jest zamienione na "llama"

Oczekiwany wydruk:
GEMMA-3
llama-3
""")

# Twój kod tutaj:


print()

# ------------------------------------------
# ZADANIE 4 — słownik
# ------------------------------------------
print("=== ZADANIE 4 ===")
print("""
Stwórz słownik `konfiguracja` z kluczami:
    "learning_rate": 0.01
    "batch_size": 16
    "epoki": 10

Potem:
- dodaj klucz "optimizer" o wartości "Adam"
- zmień "epoki" na 30
- wypisz sam optimizer (po kluczu)
- wypisz cały słownik

Oczekiwany wydruk:
Adam
{'learning_rate': 0.01, 'batch_size': 16, 'epoki': 30, 'optimizer': 'Adam'}
""")

# Twój kod tutaj:


print()

# ------------------------------------------
# ZADANIE 5 — krotka i lista
# ------------------------------------------
print("=== ZADANIE 5 ===")
print("""
1. Stwórz krotkę `wymiary` = (224, 224, 3)
   Wypisz szerokość (pierwszy element) i liczbę kanałów (ostatni element).
2. Stwórz pustą listę `straty`.
   W pętli for po range(1, 4) dopisz do niej round(1.0 / krok, 4).
   Wypisz listę oraz jej długość (len).

Oczekiwany wydruk:
224 3
[1.0, 0.5, 0.3333]
3
""")

# Twój kod tutaj:


print()

# ------------------------------------------
# ZADANIE 6 — zbiory
# ------------------------------------------
print("=== ZADANIE 6 ===")
print("""
tagi_a = ["kot", "pies", "kot", "las"]
tagi_b = ["pies", "ptak", "las"]

Zamień obie listy na zbiory i połącz je operatorem | 
(suma: słowa, które są w którymkolwiek zbiorze, bez duplikatów).
Wypisz zbiór oraz jego długość.

Kolejność elementów w zbiorze może być inna. Liczy się zawartość.
Długość ma być 4. W zbiorze mają być: kot, pies, las, ptak.
""")

# Twój kod tutaj:


print()

# ------------------------------------------
# ZADANIE 7 — for, enumerate, if / elif / else
# ------------------------------------------
print("=== ZADANIE 7 ===")
print("""
dokladnosci = [0.62, 0.74, 0.86, 0.93]

Dla każdej wartości (enumerate, epoka od 0) wypisz linię:
    Epoka X: Y → ocena

Ocena:
- poniżej 0.70 → słabo
- od 0.70 włącznie do poniżej 0.90 → dobrze
- od 0.90 włącznie → bardzo dobrze

Oczekiwany wydruk:
Epoka 0: 0.62 → słabo
Epoka 1: 0.74 → dobrze
Epoka 2: 0.86 → dobrze
Epoka 3: 0.93 → bardzo dobrze
""")

# Twój kod tutaj:


print()

# ------------------------------------------
# ZADANIE 8 — while i licznik
# ------------------------------------------
print("=== ZADANIE 8 ===")
print("""
Start: loss = 0.8, krok = 0.
W pętli while, dopóki loss >= 0.3:
- zwiększ krok o 1
- ustaw loss = round(loss - 0.15, 2)
- wypisz "Krok X: loss = Y"

Po pętli wypisz, ile kroków wykonano.

Oczekiwany wydruk:
Krok 1: loss = 0.65
Krok 2: loss = 0.5
Krok 3: loss = 0.35
Krok 4: loss = 0.2
Wykonano kroków: 4
""")

# Twój kod tutaj:


print()
print("Koniec powtórki. Napisz „sprawdź”, gdy kod będzie gotowy.")
