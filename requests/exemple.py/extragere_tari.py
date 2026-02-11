import random



class Lotto:
    def __init__(self, cate, maxim):
        self.n = cate
        self.min = 1
        self.max = maxim

    def genereaza_numar(self):
        return random.randint(self.min , self.max)
    # varianta 1 de extragere (nu se repet cifrele)
    def genereaza_numare(self):
        numere = []
        while len(numere) < self.n:
            numar_nou = self.genereaza_numar()
            if numar_nou not in numere:
                numere.append(numar_nou)
        return numere
    
LottoRomania=Lotto(6,54)
print("Romania: ", LottoRomania.genereaza_numare())
LottoItalia=Lotto(6,80)
print("Italia: ", LottoItalia.genereaza_numare())
LottoPolonia=Lotto(18,70)
print("Polonia: ", LottoPolonia.genereaza_numare())