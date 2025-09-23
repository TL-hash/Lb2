from math import sqrt

x1, y1 = map(float, input("Enter 1st vertex: ").split())
x2, y2 = map(float, input("Enter 2nd vertex: ").split())
x3, y3 = map(float, input("Enter 3d vertex: ").split())

a = sqrt((x2 - x1)**2 + (y2 - y1)**2)
b = sqrt((x3 - x2)**2 + (y3 - y2)**2)
c = sqrt((x1 - x3)**2 + (y1 - y3)**2)

pp = (a + b + c)/2
s = sqrt(pp*(pp - a)*(pp - b)*(pp - c))
p = a + b + c

print("Периметр: ", f"{p:.2f}")
print("Площадь: ", f"{s:.2f}")