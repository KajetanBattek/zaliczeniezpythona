def sprawdz_typ(typ_argumentu):
    def wrapper(*args):
        for arg in args:
            if not isinstance(arg, typ_argumentu):
                print("Błąd")
                return None
        return typ_argumentu
    return wrapper

@sprawdz_typ(int)
def dodaj(a,b):
    return a+b

print(dodaj( 1, 2))