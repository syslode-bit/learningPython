#A.1
a = 4
if a < 10:
    b = 20
else:
    b = 30

time = 13
if time < 12:
    print('Morning')
else:
    print('Afternoon')

marks = 85
remarks = False
if marks >= 70:
    remmarks = True
else:
    remarks = False

# A.2
x = 3
y = 3.0 
print('x and y are equal' if x == y else 'x and y are not equal')

# E.1
n = int(input())
if n % 2 == 0:
    print('Even')
else:
    print('odd')

 # E.2
year = int(input())

if year % 4 == 0:
    print('Leap')
else:
    print('Normal')

# E.3
r = int(input())
s = int(input())
a = int(input())
greatest  = ''
if r > s and r > a:
    greatest = "Ram"
elif s > r and s > a:
    greatest = "Shyam"
elif a > r and a > s:
    greatest = 'Ajay'
else:
    greatest = "all are equal"

# E.4
a1 = int(input())
a2 = int(input())
a3 = int(input())
angleSum = a1+a2+a3

if angleSum == 180:
    print('Triangle is valid')
else:
    print('Triangle is invalid')

# E.5
n = int(input())
absVal = abs(n)
print(absVal)

# E.6
l = int(input())
b = int(input())
area = l*b
perim = 2*(l+b)

if area > perim:
    print("Area is greater than perimeter")
else:
    print("Area is not greater than perimeter")

# E.7
x1,x2,y1,y2,x3,y3 = map(int, input().split())
area = x1 * (y2-y3) + x2*(y3-y1) + x3*(y1-y2)

if area == 0:
    print("Points are collinear")
else:
    print("Points are non collinear")

# E.8:
import math as m
cx = int(input())
cy = int(input())
rad = int(input())
px = int(input())
py = int(input())

dist = (px - cx) ** 2 + (py - cy) ** 2 < r ** 2
if dist:
    print('point is inside')
else:
    print("point is not inside")

# E.9
x = int(input())
y = int(input())
lies = ''
if x == 0 and y == 0:
    lies = 'origin'
elif y == 0:
    lies = 'Y axis'
elif x == 0:
    lies = 'X axis'
else:
    lies = "not on origin or axes"

# E.10:
year = int(input())

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(year, "is a leap year")
else:
    print(year, "is not a leap year")

# E.11
a, b, c = map(int, input("Enter three sides: ").split())

if a + b > c and b + c > a and a + c > b:
    print("Valid triangle")
else:
    print("Not a valid triangle")

# E.12
a, b, c = map(float, input("Enter three sides: ").split())

# Validity check
if not (a + b > c and b + c > a and a + c > b):
    print("Not a valid triangle")
else:
    if a == b and b == c:
        print("Equilateral triangle")
    elif a == b or b == c or a == c:
        print("Isosceles triangle")
    else:
        print("Scalene triangle")

    # Right-angled check:
    if (a**2 + b**2 == c**2) or (b**2 + c**2 == a**2) or (a**2 + c**2 == b**2):
        print("Also a right-angled triangle");