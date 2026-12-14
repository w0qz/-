event_count = 0
for i in range(10):
    number = int(input())
    if number % 2 == 0:
        event_count += 1
    if event_count == 10:
        print('YES')
    else:
        print('NO')
