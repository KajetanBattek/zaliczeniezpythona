import datetime

class jakisBlad(Exception):
    pass


def obliczRokUrodzenia(sciezka):
    try:
        plik = open(sciezka, 'r')
        odczyt = int(plik.read())
        dataUrodzenia = datetime.date.today().year - odczyt
        return dataUrodzenia
    except FileNotFoundError:
        print("Błąd, nie znaleziono pliku!")
    except ValueError:
        print("Zawartość pliku nie jest poprawną liczbą!")
    except Exception as ex:
        print(f"Wystąpił błąd: {ex}")
    finally:
        if plik:
            plik.close()



sciezka = "wiek.txt"
if obliczRokUrodzenia(sciezka) is not None:
    print(obliczRokUrodzenia(sciezka))