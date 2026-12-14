import random
secret_number = random.randint(1, 10)
for i in range(3):
    user_guess = int(input())
    if  user_guess == secret_number:
        print('Угадали!')
        break
    elif user_guess < secret_number:
        print('Неверно. Загаданное число больше.')
    else:
        print('Неверно. Загаданное число меньше.')
else:
    print(f'Вы не угадали. Загаданное число: {secret_number}')

