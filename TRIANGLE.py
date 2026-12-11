import math
a = float(input("Enter equilateral side = "))
area1 = 0.433 * a * a
print("Equilateral area =", area1)
a = float(input("Enter equal side = "))
b = float(input("Enter base = "))
h = math.sqrt(a*a - b*b/4)
area2 = (b*h)/2
print("Isosceles area =", area2)
a = float(input("Enter first side = "))
b = float(input("Enter second side = "))
c = float(input("Enter third side = "))
s = (a+b+c)/2
area3 = math.sqrt(s*(s-a)*(s-b)*(s-c))
print("Scalene area =", area3)
