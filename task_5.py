n = int(input())

d1 = n // 1000
d2 = (n // 100) % 10
d3 = (n // 10) % 10
d4 = n % 10

if d1 % 2 == 0:
    print("*", end="")
else:
    print(d1, end="")
if d2 % 2 == 0:
    print("*", end="")
else:
    print(d2, end="")
if d3 % 2 == 0:
    print("*", end="")
else:
    print(d3, end="")
if d4 % 2 == 0:
    print("*") 
else:
    print(d4)







    