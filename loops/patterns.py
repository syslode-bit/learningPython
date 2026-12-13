'''
Steps to print patterns in python:
1. Decide the number of rows and columns
    > Outer loop is rows and inner loop is columns
2. Iterate rows
    > Write an outer loop to iterate the numebr of rows using for loop and range() function
3. Iterate columns:
    > Write an inner loop to iterate the numebr of columns, the internal loop iterations depend on the outer loop iterations
4. Print what is being asked
5. Add a new line after each iteration of the outer loop

'''

'''
## PATTERN 01 ##
1  
2 2  
3 3 3  
4 4 4 4  
5 5 5 5 5
'''
print('PATTERN 01')
for i in range(1,6):
    for j in range(i):
        print(i,end='')
    print()
print()

'''
## PATTERN 02 ##
1 
1 2 
1 2 3 
1 2 3 4 
1 2 3 4 5   
'''
print('PATTERN 02')
for i in range(1,6):
    for j in range(1,i+1):
        print(j,end='')
    print()
print()
'''
## PATTERN 03 ## INVERTED PYRAMID
1 1 1 1 1 
2 2 2 2 
3 3 3 
4 4 
5
'''
print('PATTERN 03')
b = 0
for i in range(5,0,-1):
    b += 1
    for j in range(1,i+1):
        print(b,end='')
    print()
print()

'''
## PATTERN 04##
5 5 5 5 5 
5 5 5 5 
5 5 5 
5 5 
5
'''
print('PATTERN 04')
rows = 5
num = rows
for i in range(rows,0,-1):
    for j in range(0,i):
        print(num,end='')
    print()

'''
## PATTERN 05 ##
0 1 2 3 4 5 
0 1 2 3 4 
0 1 2 3 
0 1 2 
0 1
'''
print('PATTERN 05')
for i in range(5,0,-1):
    for j in range(0,i+1):
        print(j,end='')
    print()
print()
'''
## PATTERN 06 ##
1 
3 3 
5 5 5 
7 7 7 7 
9 9 9 9 9
'''
print('PATTERN 06')
rows = 5
i = 1
while i <= rows:
    j = 1
    while j <= i:
        print((i*2-1),end='')
        j += 1
    i += 1
    print()