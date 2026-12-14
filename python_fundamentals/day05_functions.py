# ============================================
# DZIEŃ 5 - FUNKCJE
# Python dla AI/ML
# ============================================
# Funkcja to nazwany kawałek kodu, który można wywołać wiele razy.
# W ML pakujemy w funkcje: metryki, jeden krok treningu, early stopping.

print("=== DZIEŃ 5: FUNKCJE ===\n")

# ------------------------------------------
# 1. DEFINICJA I WYWOŁANIE
# ------------------------------------------
print("=== 1. def I WYWOŁANIE ===\n")

def przywitaj_trening(nazwa_modelu):
    print(f"Start treningu modelu: {nazwa_modelu}")

przywitaj_trening("Gemma")
przywitaj_trening("Llama")
print()

# ------------------------------------------
# 2. return — FUNKCJA ODDAJE WYNIK
# ------------------------------------------
print("=== 2. return ===\n")

def oblicz_accuracy(poprawne, wszystkie):
    """Zwraca dokładność jako ułamek od 0 do 1."""
    return poprawne / wszystkie

dokladnosc = oblicz_accuracy(87, 100)
print(f"Accuracy: {dokladnosc}")
print()

# ------------------------------------------
# 3. ARGUMENTY DOMYŚLNE
# ------------------------------------------
print("=== 3. ARGUMENTY DOMYŚLNE ===\n")

def opis_treningu(epoki, learning_rate=0.001, optimizer="Adam"):
    print(f"epoki={epoki}, lr={learning_rate}, optimizer={optimizer}")

opis_treningu(10)                          # lr i optimizer z domyślnych
opis_treningu(20, learning_rate=0.0003)    # nadpisujemy tylko lr
print()

# ------------------------------------------
# 4. WIELE WARTOŚCI (zwrot krotki)
# ------------------------------------------
print("=== 4. ZWROT WIELU WARTOŚCI ===\n")

def statystyki_loss(losses):
    """Zwraca (minimum, maksimum, średnia)."""
    srednia = sum(losses) / len(losses)
    return min(losses), max(losses), round(srednia, 4)

historia = [0.9, 0.6, 0.4, 0.25]
najmniejszy, najwiekszy, sredni = statystyki_loss(historia)
print(f"min={najmniejszy}, max={najwiekszy}, średnia={sredni}")
print()

# ------------------------------------------
# ZADANIE 1 - FUNKCJA Z return I PROGIEM
# ------------------------------------------
print("=== ZADANIE 1: Funkcja logiczna ===")
print("""
Napisz funkcję `czy_model_gotowy(loss, prog=0.1)`, która:
- zwraca True, gdy loss < prog
- zwraca False w przeciwnym razie
Wywołaj ją dla loss=0.08 i loss=0.3 i wypisz oba wyniki.
Twój kod poniżej:
""")

# Twój kod tutaj:


print()

# ------------------------------------------
# ZADANIE 2 - JEDEN KROK TRENINGU
# ------------------------------------------
print("=== ZADANIE 2: Jeden krok ===")
print("""
Napisz funkcję `symuluj_epoke(loss)`, która:
- zwraca round(loss * 0.8, 4)
Nie drukuj nic wewnątrz funkcji — tylko return.
Wypisz wynik dla startowego loss = 0.95.
Twój kod poniżej:
""")

# Twój kod tutaj:


print()

# ------------------------------------------
# ZADANIE 3 - FUNKCJA + PĘTLA
# ------------------------------------------
print("=== ZADANIE 3: Funkcja zbiera listę ===")
print("""
Napisz funkcję `zbierz_straty(start, epoki)`, która:
- wykonuje dokładnie `epoki` iteracji, krok = 1, 2, ..., epoki
- w każdej iteracji dopisuje round(start / krok, 4) do listy
- zwraca tę listę (nic nie drukuje w środku)
Wywołaj zbierz_straty(1.0, 4) i wypisz listę.
Dla tych argumentów lista to [1.0, 0.5, 0.3333, 0.25].
Twój kod poniżej:
""")

# Twój kod tutaj:


print()

# ------------------------------------------
# ZADANIE 4 - MAŁY PROJEKT
# ------------------------------------------
print("=== ZADANIE 4: Trening jako funkcja ===")
print("""
Napisz funkcję `trenuj_model(start_loss, max_epok, prog=0.15)`, która:
- w pętli (while albo for) zmniejsza loss: loss = round(loss * 0.8, 4)
- zapisuje każdy loss do listy
- przerywa wcześniej (break), gdy loss < prog
- przerywa też, gdy liczba epok dojdzie do max_epok
- zwraca krotkę (wykonane_epoki, historia)
Wywołaj trenuj_model(0.95, 8) i wypisz oba elementy wyniku.
Twój kod poniżej:
""")

# Twój kod tutaj:


print()

# ============================================
# PODSUMOWANIE DNIA 5
# ============================================
print("=" * 50)
print("PODSUMOWANIE DNIA 5")
print("=" * 50)
print("""
Nauczyłeś się:
- def i wywołania funkcji
- return (funkcja oddaje wartość, print tylko pokazuje)
- argumentów domyślnych
- zwracania wielu wartości naraz (krotka)

W ML funkcja to sposób, żeby metryka albo krok treningu
miały jedną nazwę i dało się je powtarzać bez kopiowania kodu.
""")

print("Super! Dzień 5 — zadania przed Tobą. Jak chcesz kontynuować? 🚀")
