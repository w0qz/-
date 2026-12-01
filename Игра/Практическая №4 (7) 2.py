SEATS_PER_COMPARTMENT = 4
n = int(input('Введите номер места: '))
coupe = (n-1) //SEATS_PER_COMPARTMENT
print(f'Номер купе: {coupe}')
