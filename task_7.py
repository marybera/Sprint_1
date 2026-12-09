def digit_root(num):
    digit_sum = 0
    
    while num > 0:
        digit_sum += num % 10
        num = num // 10

    if digit_sum > 9:
        return digit_root(digit_sum)
    else:
        return digit_sum