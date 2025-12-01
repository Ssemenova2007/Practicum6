N=int(input())
M=int(input())
K=int(input())
size=N*M
if (size-N==K) or (size-M==K):
    print("успешно")
else:
    print("неосуществимо")