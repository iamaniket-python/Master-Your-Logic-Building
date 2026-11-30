a=int(input("Enter a First Number= "))
b=int(input("Enter a Second Number= "))

if a > b:
    start =a
else:
    start =b


for i in range(start ,a * b +1):
    if i % a == 0 and i % b == 0:
        print("Lcm= ",i)
        break



