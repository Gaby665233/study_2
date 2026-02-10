

x = input("introdu un numar")
print("numarul este:", x)


file_name = "numar_txt.py"


# w adica suprascrie

#  versiunea 1 - mai invechita
file_handler = open( file_name, "w")
file_handler.write(x)
file_handler.close


# versiunea 2 - mai actuala
with open( file_name, "w") as file_handler:
    file_handler.write(x)
    file_handler.write("\n")


