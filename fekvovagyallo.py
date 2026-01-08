szelesseg=int(input("Adja meg a téglala szélességét: "))
magassag=int(input("adja meg a téglalap magasságát: "))
T=szelesseg*magassag

if magassag<szelesseg:
    print("A megadott téglalap álló!", T)
elif szelesseg<magassag:
    print("A megadott téglalap fekvő!", T)
else:
    print("A téglalap egy négyzet", T)