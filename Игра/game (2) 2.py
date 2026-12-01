import math
def calculate_distance(x1, y1, x2, y2):
    return math.sqrt((x1-x2) **2 + (y1-y2) **2)
x1 = float(input('Введите x первой точки: '))
y1 = float(input('Введите y первой точки: '))
x2 = float(input('Введите x второй точки: '))
y2 = float(input('Введите y второй точки: '))
distance = calculate_distance(x1, y1, x2, y2)
print(f'Точка 1: ({x1}, {y1})')
print(f'Точка 2: ({x2}, {y2})')
print(f'Расстояние: {distance:.2f}')
