n=int(input())
b=[2,3,4,5]
c=[6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]

if n%2 != 0 :
    print("Weird")

elif n%2 == 0 and n in b:
    print("Not Weird")

elif n%2 == 0 and n in c:
    print("Weird")
else:
    n%2 == 0 and n>20
    print("Not Weird")