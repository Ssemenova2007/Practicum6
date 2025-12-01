K=int(input())
p=0
for i in range(K//5+1):
    for j in range(K//7+1):
          if (i*5)+j*7==K:
              p=p+1
              break
if p==0:
    print("нет")
else:
    print("да")
