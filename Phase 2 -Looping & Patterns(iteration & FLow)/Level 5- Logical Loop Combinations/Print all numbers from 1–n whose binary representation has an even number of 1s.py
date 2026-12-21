n=int(input("Enter a Number= "))

for i in range(1 , n+1):
    binary= bin(i)
    count =binary.count("1")

    if count % 2 == 0:
        print(i,end=" ")
