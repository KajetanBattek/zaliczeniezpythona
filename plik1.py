import pathlib
import datetime
import os
# --- Krok a: Zaimportuj klasy Path i datetime ---
from pathlib import Path


def generuj_raport_pathlib():
    # Pobranie dzisiejszej daty w formacie RRRR-MM-DD
    dzisiejsza_data = datetime.date.today()
    format_daty = dzisiejsza_data.strftime("%Y-%m-%d")

    # --- Krok b: Stwórz obiekt Path dla folderu głównego ---
    folder_glowny = Path("raporty_dzienne")

    # --- Krok c: Użyj operatora / do stworzenia pełnej ścieżki ---
    # Ścieżka będzie wyglądać: raporty_dzienne/RRRR-MM-DD/raport.txt
    sciezka_do_pliku = folder_glowny / format_daty / "raport.txt"

    print(f"Ścieżka do pliku raportu: {sciezka_do_pliku}")

    # --- Krok d: Upewnij się, że struktura folderów istnieje ---
    # .parent odnosi się do folderu (RRRR-MM-DD)
    # mkdir(parents=True) - tworzy wszystkie brakujące foldery nadrzędne
    # exist_ok=True - nie zgłasza błędu, jeśli foldery już istnieją
    try:
        sciezka_do_pliku.parent.mkdir(parents=True, exist_ok=True)
        print(f"Utworzono strukturę folderów: {sciezka_do_pliku.parent}")
    except Exception as e:
        print(f"Błąd podczas tworzenia folderów: {e}")
        return

    # --- Krok e: Zapisz dowolny tekst do pliku ---
    tresc_raportu = f"To jest treść raportu wygenerowanego {dzisiejsza_data} dla zadania z modułu pathlib."

    # write_text() jest wygodną metodą do szybkiego zapisu tekstu
    try:
        sciezka_do_pliku.write_text(tresc_raportu, encoding="utf-8")
        print(f"Zawartość zapisana do pliku: {sciezka_do_pliku}")
    except Exception as e:
        print(f"Błąd podczas zapisu pliku: {e}")
        return

    # --- Krok f: Wczytaj zawartość pliku z powrotem i wyświetl ---
    print("\n--- Weryfikacja zapisu (Wczytana treść) ---")
    try:
        wczytana_tresc = sciezka_do_pliku.read_text(encoding="utf-8")
        print(f"'{wczytana_tresc}'")
    except Exception as e:
        print(f"Błąd podczas odczytu pliku: {e}")
        return

    # --- Krok g: Wyświetl atrybuty obiektu Path ---
    print("\n--- Atrybuty obiektu Path ---")

    # resolve() zwraca pełną, absolutną ścieżkę
    print(f"1. Pełna (absolutna) ścieżka (resolve()): {sciezka_do_pliku.resolve()}")

    # name zwraca samą nazwę pliku (np. 'raport.txt')
    print(f"2. Nazwa pliku (.name): {sciezka_do_pliku.name}")

    # parent zwraca obiekt Path reprezentujący folder nadrzędny
    print(f"3. Folder nadrzędny (.parent): {sciezka_do_pliku.parent}")


# Uruchomienie funkcji
if __name__ == "__main__":
    generuj_raport_pathlib()

    # Opcjonalnie: usunięcie stworzonych folderów dla porządku
    # from shutil import rmtree
    # try:
    #     rmtree("raporty_dzienne")
    #     print("\nUsunięto tymczasowy folder 'raporty_dzienne'.")
    # except Exception:
    #     pass

