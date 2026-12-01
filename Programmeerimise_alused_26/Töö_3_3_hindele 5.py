print("*** Arvude mäng ***")
print()
#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
while 1:
    try:
        a = abs(int(input("Sisesta täisarv => ")))
        break
    except ValueError:
         print("See ei ole täisarv")
#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
if a==0:
    print("Nulliga pole mõtet midagi teha")
else:
#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
    print("Määrame, mitu paaris- ja mitu paaritut numbrit arvus on.")
    print()
    c = b = a
    paaris =0
    paaritu = 0
    while b > 0:
        if b % 2 == 0:
            paaris +=1
        else:
            paaritu +=1
        b = b // 10
    
    print("Paaris:",paaris)
    print("Paaritu:",paaritu)
    print()
#''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
    print("*Pöörame* sisestatud arvu ümber")
    print()
    b=0
    while a > 0:
        number = a % 10
        a = a // 10
        b = b * 10
        b += number
    print("*Pööratud* arv", b)
    print()
#''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
    print("Kontrollime Syracuse’i hüpoteesi")
    print()
    if c % 2 == 0:
        print(f"{c} - Paaris arv. Jagame 2-ga.")
    else:
        print(f"{c} - Paaritu arv. Korrutame 3-ga, liidame 1 ja jagame 2-ga.")
    while c != 1:
        if c % 2 == 0:
            c = c / 2
        else:
            c = (3*c + 1) / 2
        print(c, end=" ")
    print()
    print("Teoreem on tõestatud")
