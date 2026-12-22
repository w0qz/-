prices_list = [1500, 500, 2000, 3500, 1000, 4500]
max_price = max(prices_list)
min_price = min(prices_list)
total_price = sum(prices_list)
average_price = total_price / len(prices_list)
print(f'Самый дорогой товар: {max_price}')
print(f'Самый дешевый товар: {min_price}')
print(f'Общая стоимость всех товаров: {total_price}')
print(f'Средняя цена товара: {average_price}')
