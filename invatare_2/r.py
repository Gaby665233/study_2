file_name = "numar_txt.py"

# r citeste
# versiunea 1 - mai invechita
file_handler = open( file_name, "r")

continut = file_handler.read()
print(continut)
file_handler.close()

# versiunea 2 - mai actuala
with  open( file_name, "r") as file_handler:
    continut = file_handler.read()
    print(continut)