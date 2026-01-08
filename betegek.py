class Beteg:
    def __init__(self, sorszam, nev, taj):
        self.sorszam = sorszam
        self.nev = nev
        self.taj = taj

    def varakozasi_ido(self):
        return self.sorszam * 5


betegek = []

for i in range(3):
    nev = input("Add meg a beteg nevét! ")
    taj = input("Add meg a beteg TAJ számát! ")
    betegek.append(Beteg(i, nev, taj))

for beteg in betegek:
    print(f"{beteg.sorszam}. {beteg.nev} {beteg.taj}, Várható várakozás: {beteg.varakozasi_ido()} perc.")
