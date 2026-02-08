import time

def mierz_czas(funkcja):
    def wrapper(*args, **kwargs):

        start = time.time()
        wynik = funkcja(*args, **kwargs)
        end = time.time()
        print(f"Czas: {end-start:.4f} s")
        print (wynik)
    return wrapper
@mierz_czas
def czesc(a, b):
    time.sleep(2)
    return a + b

@mierz_czas
def czesc2(imie):
    return (f"Witaj, {imie}")

czesc(2,4)

czesc2("Kajetan")