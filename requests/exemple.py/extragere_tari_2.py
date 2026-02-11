import random



class Lotto:
    def __init__(self, cate, maxim):
        self.n =  cate
        self.min = 1
        self.max = maxim

    def genereaza_numar(self):
        return random.randint(self.min , self.max)
    # varianta 1 de extragere (nu se repet cifrele)
    def genereaza_numare(self,):
        numere = []
        while len(numere) < self.n:
            numar_nou = self.genereaza_numar()
            if numar_nou not in numere:
                numere.append(numar_nou)
        return numere
    

class LottoRomania(Lotto):
    def __init__(self):
        super().__init__(6,54)

class LottoItalia(Lotto):
    def __init__(self):
        super().__init__(6,80)

class LottoPolonia(Lotto):
    def __init__(self):
        super().__init__(18,70)

lottoRomania=LottoRomania()
print("Romania: ", lottoRomania.genereaza_numare())
lottoItalia=LottoItalia()
print("Italia: ", lottoItalia.genereaza_numare())
lottoPolonia=LottoPolonia()
print("Polonia: ", lottoPolonia.genereaza_numare())