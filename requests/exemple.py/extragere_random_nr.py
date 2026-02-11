# extragere random 1-49 

import random



class Lotto:
    def __init__(self, minim, maxim):
        self.min = minim
        self.max = maxim

    def genereaza_numar(self):
        return random.randint(self.min , self.max)
    # varianta 1 de extragere (nu se repet cifrele)
    def genereaza_n_numare(self,n):
        numere = []
        while len(numere) < n:
            numar_nou = self.genereaza_numar()
            if numar_nou not in numere:
                numere.append(numar_nou)
        return numere
    
extragere = Lotto(1,49)
numere = extragere.genereaza_n_numare(6)
print(numere)
# pentru a l transforma in string ( altfel nu merge)
numere = [f"{i}\n" for i in numere]
print(numere)
# varianta 2 de extragere |(se repet)
# for i in range(6):
#     nr = extragere.genereaza_numar()
#     print(nr)
#     with open("numere_extrase.py","a") as file_writer:
#         file_writer.write(f"{nr}" + "\n")

with open("numere_extrase.txt", "w" ) as file_writer:
    file_writer.writelines(numere)