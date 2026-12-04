#1. Ostunimekiri
# Loo list ['piim', 'leib', 'või']. 
# Lisa lõppu juust, algusesse munad, eemalda või. 
# Sorteeri tähestiku järgi ja väljasta iga toode eraldi real numbriga.
tooted=['piim', 'leib', 'või']
print("Algne nimekiri:\n", tooted)
tooted.append('juust')
print("Nimekiri pärast juustu lisamist:\n", tooted)
tooted.insert(0, 'munad')
print("Nimekiri pärast munade lisamist:\n", tooted)
tooted.remove('või')
print("Nimekiri pärast või eemaldamist:\n", tooted)
tooted.sort()
print("Nimekiri pärast sorteerimist:\n", tooted)

for i, toode in enumerate(tooted, 1):
    print(f"{i}. {toode}")
#2. Hinded
# Antud on hinnete list. 
# Väljasta hinnete arv, keskmine (kaks komakohta), parim ja halvim hinne ning mitu viit on.
hinnad=[3, 5, 4, 2, 5, 1, 3, 4, 5]
print("Hunnad on:", hinnad)
print("Hinnete arv:", len(hinnad))
keskmine = sum(hinnad) / len(hinnad)
print("Keskmine hinne: {:.2f}".format(keskmine))
print("Parim hinne:", max(hinnad))
print("Halvim hinne:", min(hinnad))
print("Viite on:", hinnad.count(5))

#3. Nädalapäev
# Salvesta nädalapäevade nimed listi. 
# Küsi number 1–7 ja väljasta vastav päev ilma if…elif-ahelata, kasutades indeksit. 
# Kontrolli, et number oleks õiges vahemikus.  
nadalapaevad = ["esmaspäev", 
                "teisipäev", 
                "kolmapäev", 
                "neljapäev", 
                "reede", 
                "laupäev", 
                "pühapäev"]
while True:
    try:
        number = int(input("Sisesta number 1–7: "))  # kui sisestatud 2
        if 1 <= number <= 7:
            break
        else:
            print("Palun sisesta number vahemikus 1–7.")
    except ValueError:
        print("See ei ole täisarv")
print(f"{number}. päev on {nadalapaevad[number - 1]}")  #kui sisestatud 2, siis väljasta "2. päev on teisipäev"
#4. Viis arvu
# Küsi kasutajalt 5 arvu ja salvesta need listi. 
# Väljasta list sisestamise järjekorras, tagurpidi ja kasvavalt sorteerituna.
arvud = []
for i in range(5):
    while True:
        try:
            arv = float(input(f"Sisesta {i + 1}. arv: "))
            arvud.append(arv)
            break
        except ValueError:
            print("See ei ole arv.")
print("Sisestatud arvud:", arvud)
print("Arvud tagurpidi:", arvud[::-1])  # tagurpidi arvud.reverse()
print("Arvud kasvavalt sorteerituna:", sorted(arvud))
print("Arvud kahanevalt sorteerituna:", sorted(arvud, reverse=True))

#5. Paaris ja paaritu
# Loo 10 juhusliku arvuga list (1–100). 
# Jaga arvud kahte uude listi: paarisarvud ja paaritud arvud. Väljasta mõlemad listid ja nende pikkused.
from random import *    
arvud=[]
for i in range(10):
    arvud.append(randint(1, 100))
print("Juhuslikud arvud:", arvud)
paarisarvud = []
paaritud_arvud = []
for arv in arvud:
    if arv % 2 == 0:
        paarisarvud.append(arv)
    else:
        paaritud_arvud.append(arv)
print("Paarisarvud:\n", paarisarvud,"kokku:", len(paarisarvud))
print("Paaritud arvud:\n", paaritud_arvud,"kokku:", len(paaritud_arvud))