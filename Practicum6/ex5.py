move=input().split('-')
startpoint=(move[0])
endpoint=(move[1])
startlet=(startpoint[0]) #буква начала хода
startdig=int(startpoint[1]) #цифра начала хода
print(startlet,startdig)
endlet=(endpoint[0]) # буква конца хода
enddig=int(endpoint[1]) # цифра конца хода
print(endlet,enddig)
ds=0
de=0
I=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']
for i in range(len(I)):
    if I[i]==startlet:
        ds=i+1
for j in range(len(I)):
    if I[j]==endlet:
        de=j+1
print(ds,de)
if (abs(ds-de)==1 and abs(startdig-enddig)==2) or (abs(ds-de)==2 and abs(startdig-enddig)==1) :
    print("верно")
else:
    print("ошибка")





