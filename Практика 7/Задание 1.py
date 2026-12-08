month = int(input())
match month:
    case 12 | 1 | 2:
        season = 'зима'
        emoji = '❄️'
    case 3 | 4 | 5:
        season = 'весна'
        emoji = '🌸'
    case 6 | 7 | 8:
        season = 'лето'
        emoji = '☀️'
    case 9 | 10 | 11:
        season = 'осень'
        emoji = '🍂'
    case _:
        season = 'некорректный месяц'
        emoji = '❓'
print(f'{month} - {season} {emoji}')

