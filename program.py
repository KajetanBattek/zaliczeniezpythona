zakupy = []
while True:
    produkt = input("Podaj produkt (lub koniec): ")
    if produkt.lower() == "koniec":
        break
    zakupy.append(produkt)

for i, produkt in enumerate(zakupy, start=1):
    print(f"{i}. {produkt.title()}")
