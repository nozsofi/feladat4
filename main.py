gyumolcsok = ["alma", "citrom", "banán", "szőlő"]

print("Gyümölcsök listája:")

for gyumolcs in gyumolcsok:
    print(gyumolcs)

print()

i = 0

while i < len(gyumolcsok):

    if gyumolcsok[i] == "banán":
     print("Megtaláltam a banánt!")

    i = i + 1