cyfry = []

try:
    with open("liczby.txt", "r", encoding="utf-8") as number:
        for liczba in number:
            cyfry = [int(cyfra) for cyfra in number.read().split()]
            print(cyfry)
except FileNotFoundError:
    print("Brak pliku!")

#jeden
jeden, dwa, trzy = sorted(set(cyfry), key=cyfry.count, reverse=True)[:3]
print(jeden * dwa * trzy)

#dwa
jeden, dwa, trzy = sorted(set(cyfry), key=cyfry.count, reverse=False)[:3]
print(jeden * dwa * trzy)