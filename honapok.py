def honap(szam):
    if szam in (12, 1, 2):
        return "Tél"
    elif szam in (3, 4, 5):
        return "Tavasz"
    elif szam in (6, 7, 8):
        return "Nyár"
    elif szam in (9, 10, 11):
        return "Ősz"
    else:
        return "Nincs ilyen hónap!"


while True:
    bemenet = input("Adja meg hányadik hónap van:(1-12) ")
    
    if bemenet == "":
         break
    
    honap_szam = int(bemenet)
    evszak = honap(honap_szam)
    print(evszak)