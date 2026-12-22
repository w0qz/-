data = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
first_three = data[:3]
last_three = data[:-3]
reversed_data = data[::-1]
odd_index_items = data[1::2]
print(f'Первая тройка: {first_three}')
print(f'Последняя тройка: {last_three}')
print(f'В обратном порядке: {reversed_data}')
print(f'С нечётными индексами: {odd_index_items}')