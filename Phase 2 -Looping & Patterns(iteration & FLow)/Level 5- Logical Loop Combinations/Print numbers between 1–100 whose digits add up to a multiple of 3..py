for i in range(1, 101):
    digit_sum = 0
    temp =i

    while temp > 0:
        digit_sum += temp % 10
        temp //=10

    if digit_sum % 3 == 0:
        print(i, end =",")
