# 1. Write a program to print the first 10 natural numbers using a while loop. Each number should be printed on a new line.
i = 1
while i < 11:
    print(i)
    i  += 1

# 2. Write a program to display numbers from -10 to -1 using a for loop.
for i in range(-10,0):
    print(i)

# 3. Write a program to display a message “Done” after the successful execution of a for loop that iterates from 0 to 4.
for i in range(0,5):
    print(i)
else:
    print('done')

# 4. Write a program that accepts a number from the user and calculates the sum of all numbers from 1 up to that number.
num = 5
total = 0
for i in range(1,num+1):
    total += i
print(total)

# 5. Create a program that takes an integer and prints its multiplication table from 1 to 10.
num = 5
for i in range(1,11):
    print(num*i)

# 6. Write a program that takes an integer n and prints the cube of every number from 1 to n in the format: Current Number is : 1 and the cube is 1.
num = 3
for i in range(1,num+1):
    print(f"Current number is: {i} and the cube is: {pow(i,3)} ")

# ----------------------------------------------------------------------------------------------------------------------------------
'''# 7. Given a list of numbers, iterate through it and print numbers that satisfy these conditions:
            1. The number must be divisible by five.
            2. If the number is greater than 150, skip it and move to the next.
            3. If the number is greater than 500, stop the loop entirely.
'''
nums = [12, 75, 150, 180, 145, 525, 50]
for n in nums:
    if n >  500:
        break
    elif n > 150:
        continue
    else:
        if n % 5 == 0:
            print(n)

# 8. Given a list of numbers, use a loop to count how many times a specific number (e.g., 10) appears.
inputList = [10, 20, 10, 30, 10, 40, 50]
target = 10
count = 0
for ele in inputList:
    if ele == target:
        count += 1
print(f'{target} appears {count} times')

# 9. Given a Python list, use a loop to print only the elements that are located at odd index positions (index 1, 3, 5, etc.).
my_list = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
output_list = []

for i in range(1,len(my_list),2):
    output_list.append(my_list[i])
print(output_list)

# 10. Given a list, iterate it in reverse order and print each element.
# do after list chapter is completed

# 11. Write a program that takes a string and reverses it using a for loop. While Python’s [::-1] shortcut is famous, reversing a string manually is a classic way to understand how sequences are constructed.
s = 'Python'
srev = ''

for ch in s:
    srev = ch + srev
print(srev)

# 12. Write a program that counts the total number of vowels and consonants in a given sentence, ignoring spaces and special characters.
s = "Loops are Fun!"
vowels = 'aeiou'
countV = 0
countC = 0
for ch in s.lower():
    if ch.isalpha():
        if ch in vowels:
            countV += 1
        else:
            countC += 1

print(f'Vowels: {countV} \nConsonants: {countC}')

# 13. Write a program to count the total number of digits in a given integer using a while loop.
num = 75869
count = 0

while num != 0:
    num = num // 10
    count += 1
print(count)

# 14. Write a program to reverse a given integer number (e.g., 76542 should become 24567).
n = 76542
revnum = 0

while n != 0:
    digit = n % 10
    revnum = (revnum*10) + digit
    n = n // 10
print(revnum)

# 15: Write a program to find the largest and smallest digit within a given integer (e.g., in 75869, the largest is 9 and the smallest is 5).
n = 84850929481
smallest = 9
largest = 0

while n != 0:
    digit = n % 10
    if digit > largest:
        largest = digit
    if digit < smallest:
        smallest = digit
    n = n // 10
print(f"Largest digit: {largest}\nSmallest digit: {smallest}")

# 16: Write a program to check if a given number is a palindrome. A palindrome number is a number that remains the same when its digits are reversed (e.g., 121, 343).
num = 121
n = num
revnum = 0
while n != 0:
    digit = n % 10
    revnum = (revnum * 10) + digit
    n = n // 10
if revnum == num:
    print('Yes')
else:
    print('No')

# 17: Write a program to use a loop to find the factorial of a given number (e.g., 5!). The factorial of N is the product of all integers from 1 to N.
n = 5
fact = 1
for i in range(1,n+1):
    fact *= i
print(fact)

#18: The Collatz conjecture states that if you start with any positive integer n, and if n is even, divide it by 2; if n is odd, multiply it by 3 and add 1. Repeat the process. The sequence will always eventually reach 1. Write a program to print this sequence for a given number.

n = 6
print(n, end="")

while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = (3 * n) + 1
    print(f", {n}", end="")
print()

# 19: Write a program to check if a number is an Armstrong number. An Armstrong number (for a 3-digit number) is an integer such that the sum of the cubes of its digits is equal to the number itself (e.g., 153 = 1^3 + 5^3 + 3^3).
num = 153
n = num
total = 0
while n != 0:
    digit = n % 10
    total += (digit ** 3)
    n = n // 10
if total == num:
    print('yes')

# 20: Write a program to print a right-angled triangle pattern where each row contains increasing numbers up to the row number.
for i in range(1,6):
    for j in range(1,i+1):
        print(j,end='')
    print()

'''
21: Write a program to use for loop to print the following reverse number pattern:
5 4 3 2 1 
4 3 2 1 
3 2 1 
2 1 
1
'''

for i in range(5,0,-1):
    for j in range(i,0,-1):
        print(j,end='')
    print()

# 22: Write a program to print a pattern of alternate numbers from 1 to 20 (e.g., 1, 3, 5…).
for i in range(1,20,2):
    print(i, end=' ')
print()

# 23: Write a program to print a triangle pattern where each row consists of the same letter, and the letter changes (increments) with each new row.
for i in range(5):
    letter = chr(65+i)
    for j in range(i+1):
        print(letter,end='')
    print()

# 24: Print a 5*5 square of stars where the middle is empty, leaving only the border.
size = 5
for i in range(size):
    for j in range(size):
        if i == 0 or i == size-1 or j == 0 or j == size-1:
            print('*', end = '')
        else:
            print(' ',end = '')
    print()

'''
# 25: Write a program to print the following pattern using nested loops:
* 
* * 
* * * 
* * * * 
* * * * * 
* * * * 
* * * 
* * 
*
'''
for i in range(5):
    for j in range(i+1):
        print('*',end='')
    print()
for i in range(4,0,-1):
    for j in range(i,0,-1):
        print('*',end='')
    print()