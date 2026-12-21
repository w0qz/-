number = int(input('Введите натуральное число: '))
last_digit = number % 10
count_three = 0
count_last_digit = 0
count_even = 0
sum_gt_five = 0
prod_gt_seven = 1
count_zero_five = 0
while number > 0:
    digit = number % 10
    if digit == 3:
        count_three += 1
    if digit == last_digit:
        count_last_digit += 1
    if digit % 2 == 0:
        count_even += 1
    if digit > 5:
        sum_gt_five += digit
    if digit > 7:
        prod_gt_seven *= digit
    if digit == 0 or digit == 5:
        count_zero_five += 1
        number //= 10
        print(f'Количество цифр 3: {count_three}')
        print(f'Количество последних цифр: {count_last_digit}')
        print(f'Количество чётных цифр: {count_even}')
        print(f'Сумма цифр больше 5: {sum_gt_five}')
        print(f'Произведение цифр больше 7: {prod_gt_seven}')
        print(f'Количество цифр 0 и 5: {count_zero_five}')
