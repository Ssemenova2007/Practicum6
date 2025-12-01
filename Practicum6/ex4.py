check=list(input("Введите клетку:"))
if (check[0] == "a" or check[0] == "c" or check[0] == "e" or check[0] == "g") and int(check[1]) % 2 == 0:
    print("белый")
else:
    print("черный")

