# A.1 program to swap a and b:
a = 2
b = 4
a,b = b,a

# A.2 program that makes use of trigonometric functions
import math as m
print(m.sin(60))
print(m.cos(60))
print(m.tan(60))
print(m.asin(0.3))
print(m.acos(-0.95))
print(m.atan(0.32))

# A.3 generate 5 random numbers in the ranvge 10 to 50, using seed value 6, and also make provision to change the seed value associated with time
import random as r
r.seed(6)
print(r.randint(10,50),r.randint(10,50),r.randint(10,50),r.randint(10,50),r.randint(10,50))

r.seed()
print(r.randint(10,50),r.randint(10,50),r.randint(10,50),r.randint(10,50),r.randint(10,50))

# A.4 use trunc() floor() and ceil() on some numbers and note the difference

print(m.trunc(-2.8),m.trunc(-0.5),m.trunc(0.2),m.trunc(1.5),m.trunc(2.9))
print(m.floor(-2.8),m.floor(-0.5),m.floor(0.2),m.floor(1.5),m.floor(2.9))
print(m.ceil(-2.8),m.ceil(-0.5),m.ceil(0.2),m.ceil(1.5),m.ceil(2.9))

'''
Differences between trunc(), floor(), and ceil():
trunc only removes the number after the floatng point, outputs int, it does nothing else
floor outputs greatest integer value lesser than or equal to input
ceil outputs least integer value greater than or equal to input
'''
# A.5 convert deg F to deg C:

degc = 100
degf = (degc * (9/5)) + 32
print(degc,degf)

# A.6 formula to code
a = 3
b = 4
c = 5

asq = m.ceil((b ** 2) + (c ** 2) - (2 * b * c * m.cos(a)))
bsq = m.ceil((a ** 2) + (c ** 2) - (2 * a * c * m.cos(b)))
csq = m.ceil((b ** 2) + (a ** 2) - (2 * b * a * m.cos(c)))
print(asq,bsq,csq)

# B:
complexno = 2 + 3j
print(complexno.imag)
complexno = 4+2j
conj = complexno.conjugate
print(conj)

print(float(0b1100001110))
print(str(4.33))
print(divmod(29,5))
print(hex(34567))
print(round(45.6782,2))
print(m.ceil(3.556))
print(m.ceil(16.7844))
print(3.45 % 1.22)

print(7 % 7 + 7 // 7 - 7 * 7)

