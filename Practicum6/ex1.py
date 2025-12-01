import math
R=6.5
D=int(2*R)
A=int(input())
B=int(input())
if math.sqrt(A**2+B**2)<=D:
    print("да")
else:
    print("нет")