with open("numar_txt.py","r") as file_reader:
    continut = file_reader.read()

print(continut)

print(continut.split())

numere_str = continut.split()
print(numere_str)

suma = 0
for i in numere_str:
    suma += int(i)
print(suma)