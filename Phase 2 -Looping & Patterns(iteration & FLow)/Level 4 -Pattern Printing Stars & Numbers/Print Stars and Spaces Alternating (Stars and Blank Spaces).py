n=int(input("Enter a Number= "))


for i in range(1, n+1):

    for j in range(n-i):
        print("b",end=" ")

    for k in range(i):
        if k % 2 == 0:
            print("*",end=" ")
        else:
            print("b",end=" ")
    print()