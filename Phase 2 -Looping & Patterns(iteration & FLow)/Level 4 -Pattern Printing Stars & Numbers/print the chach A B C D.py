n = int(input("Enter a Number = "))
ch ="A"

for i in range(1, n+1):
    for j in range(i):
        print(ch,end =" ")

        ch = chr(ord(ch) + 1)


    print()

# A
# B C
# D E F
# G H I J
# K L M N O
