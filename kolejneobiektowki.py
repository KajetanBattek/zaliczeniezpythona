def dziennikPokladowyZapis(sciezka):
    with open("pliki.txt", "w") as plik:
        plik.write("Pierwszy wpis... \nWszystko działa...")
def dziennikPokladowyOdczyt(sciezka):
    with open("pliki.txt", "r") as plik:
        odczyt = plik.read()
        print(odczyt)

def dziennikPokladowyDopisywanie(sciezka):
    with open("pliki.txt", "a") as plik:
        plik.write("\nDodaję kolejną linijkę...")

sciezka = "dziennik.txt"
dziennikPokladowyZapis(sciezka)
dziennikPokladowyOdczyt(sciezka)
dziennikPokladowyDopisywanie(sciezka)
dziennikPokladowyOdczyt(sciezka)