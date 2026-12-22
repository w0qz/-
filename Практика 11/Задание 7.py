numbers = [10, 20, 30, 40, 50]
target_number = int(input('Введите число: '))
found = False
for i in range (len(numbers)):
    if numbers[i] == target_number:
        print(f'Индекс числа: {i}')
        found = True
        break
    else:
        print('Нет такого числа')



