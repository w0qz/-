TAX_RATE = 0.13
income = float(input('Введите годовой доход: '))
tax = income * TAX_RATE
net = income - tax
print(f'Общая сумма дохода: {income:.2f} руб.')
print(f'Сумма налога: {tax:.2f} руб.')
print(f'Сумма на руки: {net:.2f} руб.')