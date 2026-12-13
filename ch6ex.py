# D.1:
for i in range(50):
    if i % 2 == 0:
        continue
    else:
        print(i, end=' ')

print()
# D.2:
lst = ['desert','dessert','to','too','lose','loose']
s = 'Mumbai'
# i = 0
# while i <len(lst):
#     if i > 3:
#         break
#     else:
#         print(i,lst[i],s[i])
#         i += 1

for n,word in enumerate(lst):
    if n > 3:
        break
    else:
        print(n,word,s[n])

print()

# D.3:

combo = 'Nagpur-440010'
alph = 0
dig = 0

for ch in combo:
    if ch.isdigit():
        dig += 1
    elif ch.isalpha():
        alph += 1
    else:
        continue

print(alph,dig)
print()

# D.4:
# num = input()
# revnum = num[::-1]

# if num == revnum:
#     print('equal')
# else:
#     print('not equal')

# D.5
# factnum = int(input())
# factorial = 1

# for i in range(1,factnum+1):
#     factorial *= i

# print(factorial)

# D.6:
total = 0
for num in range(1,501):
    n = num
    power = len(str(num))
    total = 0

    while n > 0:
        total += (n%10)**power
        n //= 10

    if total == num:
        print(num)

# D.7

# D.8:
num = int(input())
for i in range(1,11):
    print(f"{num} * {i} = {num * i}")

# D.9:
