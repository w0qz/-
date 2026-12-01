import math
def calculate_distance(x1, y1, x2, y2):
    return math.sqrt((x1 - x2) **2 + (y1 - y2) **2)
def calculate_triangle_area(a, b, c):
    s = (a + b +c) / 2
    return math.sqrt(s * (s -a) * (s - b) * (s - c))
print('Введите координаты точке A (x y): ')
ax, ay = map(float, input().split())
print('Введите координаты точке B (x y): ')
bx, by = map(float, input().split())
print('Введите координаты точке C (x y): ')
cx, cy = map(float, input().split())
ab = calculate_distance(ax, ay, bx, by)
bc = calculate_distance(bx, by, cx, cy)
ca = calculate_distance(cx, cy, ax, ay)
area= calculate_triangle_area(ab, bc, ca)
print(f'Площадь треугольника: {area:.2f}')
