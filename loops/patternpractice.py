'''
## PATTERN 01 ##
1  
2 2  
3 3 3  
4 4 4 4  
5 5 5 5 5
'''

rows = 5
print('PATTERN 01')
for i in range(rows+1):
    for j in range(1,i+1):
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

rows = 5
print('Pattern 02')
for i in range(rows+1):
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

rows = 5
b = 0
print('Pattern 03')
for i in range(rows,0,-1):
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

rows = 5
num = rows
print('Pattern 04')
for i in range(rows,0,-1):
    for j in range(1,i+1):
        print(num,end='')
    print()
print()

'''
## PATTERN 05 ##
0 1 2 3 4 5 
0 1 2 3 4 
0 1 2 3 
0 1 2 
0 1
'''
rows = 5
print('Pattern 05')
for i in range(rows,0,-1):
    for j in range(0,i+1):
        print(j,end='')
    print()
print()

