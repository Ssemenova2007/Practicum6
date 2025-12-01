I=list(range(201))
n=int(input())
result=[int(digit) for number in I for digit in str(number)]
print(result[n-1])

