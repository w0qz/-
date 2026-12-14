n = int(input())
first = int(input())
second = int(input())
if first > second:
    largest = first
    second_largest = second
else:
    largest = second
    second_largest = first
for i in range(n - 2):
    current = int(input())
    if current > largest:
        second_largest = largest
        largest = current
    elif current > second_largest:
        second_largest = current
print('largest')
print('second_largest')

