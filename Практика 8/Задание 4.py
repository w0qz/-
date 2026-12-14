start_count = int(input())
percent = int(input())
days = int(input())
population = float(start_count)
for i in range(1, days + 1):
    print(f'{i} {population:.1f}')
    population *= (1 + percent / 100)