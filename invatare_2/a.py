x = input("introdu un numar")
print("numarul este:", x)

# 

file_name = "numar_txt.py"

# a adica adauga

# versiunea 1 - mai invechita
file_handler = open( file_name, "a")
file_handler.write(x)
file_handler.write("\n")
file_handler.close

# versiunea 2 - mai actuala
with open( file_name, "a") as file_handler:
    file_handler.write(x)
    file_handler.write("\n")

