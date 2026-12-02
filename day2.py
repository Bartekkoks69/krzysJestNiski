stacje = "roygbv"
stacje = list(stacje)

try:
    with open("tekst.txt", "r", encoding="utf-8") as plik:
        ciag = plik.read()
        znaki = list(ciag)
        #2
        # znaki = sorted(znaki, key="rvbgyo".index)
        print(znaki)
except FileNotFoundError:
    print("Brak pliku")

suma = 0
i = 0
for znak in znaki:
    dystans = 0
    while True:
        i += 1
        dystans += 1
        if stacje[i % len(stacje)] == znak:
            suma += dystans
            print(suma)
            break