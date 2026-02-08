import dataclasses


class Gracz:
    liczbaGraczy = 0
    def __init__(self, imie, hp):
        self.imie = imie
        self._hp = hp
        self.ekwipunek = Ekwipunek()
        Gracz.liczbaGraczy += 1
    def __str__(self):
        return (f"Metoda str: Gracz: {self.imie}, HP: {self.hp}")
    def __repr__(self):
        return (f"Metoda repr: Gracz: {self.imie}, HP: {self.hp}")
    def __eq__(self, other):
        return True if self.imie == other.imie and other == Gracz else False
    def __lt__(self, other):
        return True if self.hp < other.hp else False

    @property
    def hp(self):
        return self._hp
    @hp.setter
    def hp(self,nowaWartosc):
        if nowaWartosc <= 0:
            self._hp = 0
        else:
            self._hp = nowaWartosc

    def pokazStatus(self):
        print(f"Imie: {self.imie}", f"HP: {self.hp}")

    def obrazenia(self, ilosc):
        self.hp = self.hp - ilosc
        print(f"Imie: {self.imie}, aktualne HP: {self.hp}")
        if self.hp <= 0:
            print("Gracz pokonany!")
class Wojownik(Gracz):
    @classmethod
    def stworz_berserkera(cls,imie):
        return cls(imie, 105, 50)


    def __init__(self, imie, hp, sila):
        super().__init__(imie, hp)
        self.sila = sila

    def __add__(self,other):
        return Gracz(self.imie + other.imie, self.hp + other.hp, self.sila + other.sila)

    def pokazStatus(self):
        super().pokazStatus()
        print(f"Siła {self.sila}")

    def atak(self):
        print(f"Gracz {self.imie} atakuje z siłą {self.sila}")

class Mag(Gracz):
    def __init__(self, imie, hp, mana):
        super().__init__(imie, hp)
        self.mana = mana

    def pokazStatus(self):
        super().pokazStatus()
        print(f"Mana {self.mana}")

class Ekwipunek:
    def __init__(self,przedmioty = []):
        self.przedmioty = przedmioty

    def dodaj_przedmioty(self, przedmiot):
        self.przedmioty.append(przedmiot)
        print(f"Dodano przedmiot: {przedmiot}")
    def pokazPrzedmioty(self):
        print("Przedmioty:")
        for przedmiot in self.przedmioty:
            print(przedmiot)
class BrakHPError:


zwykly_gracz = Gracz(imie="Ziutek", hp=100)
zwykly_gracz2 = Gracz(imie="Ziutek", hp=100)
wojownik = Wojownik(imie="Kacper", hp=120, sila=15)
mag = Mag(imie="Pan Kleks", hp=70, mana=20)

druzyna = [zwykly_gracz, wojownik, mag]

for gracz in druzyna:
    print("-----------")
    gracz.pokazStatus()


zwykly_gracz.ekwipunek.dodaj_przedmioty("Miecz")

zwykly_gracz.ekwipunek.pokazPrzedmioty()

berserker = Wojownik.stworz_berserkera("Olaf")
berserker.pokazStatus()

print(zwykly_gracz == zwykly_gracz2)


