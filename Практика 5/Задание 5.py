B5000 = 5000
B2000 = 2000
B1000 = 1000
B500 = 500
B200 = 200
B100 = 100
amount = int(input('Введите сумму для снятия (кратную 100): '))
count_5000 = amount // B5000
amount %= B5000
count_2000 = amount // B2000
amount %= B2000
count_1000 = amount // B1000
amount %= B1000
count_500 = amount // B500
amount %= B500
count_200 = amount // B200
amount %= B200
count_100 = amount // B100
print(f'Для выдачи суммы потребуется купюр: ')
print(f'- по 5000 руб.: {count_5000} шт.')
print(f'- по 2000 руб.: {count_2000} шт.')
print(f'- по 1000 руб.: {count_1000} шт.')
print(f'- по 500 руб.: {count_500} шт.')
print(f'- по 200 руб.: {count_200} шт.')
print(f'- по 100 руб.: {count_100} шт.')