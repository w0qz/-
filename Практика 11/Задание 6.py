word = input('Введите слово: ')
chars_list = list(word)
reversed_chars = chars_list[::-1]
if chars_list == reversed_chars:
    print('Это палиндром')
else:
    print('Не палиндром')
