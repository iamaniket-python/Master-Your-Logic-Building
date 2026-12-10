for i in range(1, 5001):

    num = i
    palid = 0

    while num > 0:
        digit = num % 10
        palid = palid * 10 + digit
        num = num // 10

    if i == palid:
        print(i, end=" ")