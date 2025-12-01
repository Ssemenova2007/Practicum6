hole=list(input("Введите размер отверстия:"))
brick=list(input("Введите размер кирпича:"))
if (brick[0] and brick[2] and brick[4])<=(hole[0] and hole[2]):
    print("да")
elif (hole[0]<=hole[2]) and ((brick[0] and brick[2]) or (brick[0] and brick[4]) or (brick[2] and brick[4])<=hole[2]):
    print("да")
elif (hole[2]<=hole[0]) and ((brick[0] and brick[2]) or (brick[0] and brick[4]) or (brick[2] and brick[4])<=hole[0]):
    print("да")
else:
    print("нет")
