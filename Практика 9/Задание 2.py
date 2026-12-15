found = False
count = 0
name = input()
while name != '':
    if name == 'Александра':
        found = True
    elif name == 'Левон':
        break
    elif found:
        count += 1
    name = input()
print(count)