import io
import csv


def generuj_raport_csv_w_pamieci(dane: list[dict]) -> io.StringIO:
    plik_w_pamieci = io.StringIO()

    if dane:
        writer = csv.DictWriter(plik_w_pamieci, fieldnames=dane[0].keys())
        writer.writeheader()
        writer.writerows(dane)

    plik_w_pamieci.seek(0)
    return plik_w_pamieci


def przetworz_raport(plik):
    print(plik.read())


dane_testowe = [
    {"imie": "Jan", "nazwisko": "Kowalski", "wiek": 30},
    {"imie": "Anna", "nazwisko": "Nowak", "wiek": 25},
    {"imie": "Piotr", "nazwisko": "Wisniewski", "wiek": 40}
]

plik_wynikowy = generuj_raport_csv_w_pamieci(dane_testowe)
przetworz_raport(plik_wynikowy)