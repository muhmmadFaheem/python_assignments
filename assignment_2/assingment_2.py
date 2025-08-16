'''Part 1: Decision-Making Structures'''

'''Write a program that checks if a given number is positive, negative or zero.'''

number = int(input("Enter number for check : "))

if number > 0:
    print(f"{number} Positive Number")
elif number < 0:
    print(f"{number} Negative Number")
else :
    print(f"{number} Zero Number")
    
'''Write a program to find the larger of the two numbers.'''

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
if a > b:
    print(f"Large number is : {a}")
else :
    print(f"Large number is {b}")


'''Write a program to find the largest of the three numbers.'''

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
if a > b:
    print(f"Large number is : {a}")
elif b > c:
    print(f"Large number is : {b}")   
else :
    print(f"Large number is {c}")


'''Write a program to check if the given string “Mass” is present in the string “Saylani Mass IT”. If the string is present then display the message “string found”.'''

string = "Sylani Mass IT"

name = str(input("Check the word in just like(Sylani Mass IT) : "))

if name in string:
    print("string found")
else:
    print("string not found")
    


'''Write a program to take user’s age as input and display whether he is minor, adult or senior citizen: a. Minor age is less than 18. b. Adult age is greater than 18 and less than 60 c.
Senior citizen age is greater than 60'''

age = int(input("Enter your age: "))
if age < 18:
    print("You are Minor Citizen")
elif 18 <= age < 60:
    print("You are Adult Citizen")
else:
    print("You are Senior Citizen")


'''Write a program to take integer as input and check if it is even or odd.'''
num = int(input("Enter a number : "))

if num % 2 == 0:
    print(f"{num} is even number.")

else:
    print(f"{num} is odd number.")


'''Write a program to take two numbers and an operator (/,x,+,-) as input and perform the corresponding operation.'''

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
opt = input("Enter operator (+, -, x, /): ")

if opt == "+":
    print(num1 + num2)
elif opt == "-":
    print(num1 - num2)
elif opt == "x":
    print(num1 * num2)
elif opt == "/":
    if num2 != 0:
        print(num1 / num2)
    else:
        print("Cannot divide by zero")
else:
    print("Invalid operator")

'''Write a program to take number as input and check if it lies in the range i.e. 20(inclusive) – 40 (exclusive)'''

number = int(input("Enter a number: "))
if 20 <= number < 40:
    print("In range")
else:
    print("Out of range")
'''Write a program that ask for an integer number and checks if it is divisible by 2, 3, or both.'''

number = int(input("Enter a number whose divide to 2 or 3 : "))
if number % 2 == 0 and number % 3 == 0:
    print("Divisible by both 2 and 3")
elif number % 2 == 0:
    print("Divisible by 2")
elif number % 3 == 0:
    print("Divisible by 3")
else:
    print("Not divisible by 2 or 3")
    '''
Write a program to take user’s score as input and determine if they pass or fail (pass if score is above 60, otherwise fails.)'''
score = float(input("Enter your score: "))
print("Pass" if score > 60 else "Fail")


'''Write a program that evaluates if an input number is prime.'''

n = int(input("Enter a number : "))
if n > 1:
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            print(f"{n} is not prime number")
            break
    else:
        print(f"{n} is prime number ")
else:
    print("Not prime")
'''Write a program that takes a temperature in Celsius and checks if it is freezing, moderate or hot. a. Freezing temperature is below 0. b. Moderate temperature is greater than 0 and less than 26.c
.Hot temperature is above 26.'''

temp = float(input("Enter temperature in Celsius: "))
if temp < 0:
    print("Freezing")
elif 0 <= temp < 26:
    print("Moderate")
else:
    print("Hot")

    '''
Part-2: Loops'''

'''Write a program to print numbers from 1 to 30 using for loop.'''
for i in range(1, 31):
    print(i)
'''
Write a program to print even numbers from 1 to 50 using while loop.'''
i = 0
while i <= 50:
        i += 2
        print(i)
    
'''Write a program to print multiplication table of a given number.'''

n = int(input("Enter a number for table: "))
for i in range(1, 11):
    print(f"{n} x {i} = {n*i}")

    
'''Write a program to print odd numbers from 1 to 50 using while loop.'''

i = 1
while i <= 50:
     i+=2
     print(i)
'''Write a program to calculate the sum of all numbers from 1 to 50 using for loop.'''

total = 0
for i in range(1, 51):
    total += i
print("The Sum is: ", total)


'''Write a program to print each character of a string.'''
text = input("Enter a word : ")
for char in text:
 print(char)

'''Write a program to compute the factorial of a number using while loop.'''

n = int(input("Enter a number for factorial : "))
fact = 1
i = 1
while i <= n:
    fact *= i
    i += 1
print("Factorial :", fact)


'''Write a program to print numbers from 10 down to 1. [Hint: first check the sequence generated by range function on IDLE using this command i.e. list(range(10, 0, -1))]'''
print(" Reverse Counting ")

for i in range(10 , 0 ,-1):
    print(i)
    
'''Write a program that continues to ask user to input password until the correct password is entered.'''

crt_paswd = "faheem123"

while True:
    pswd = input("Enter password: ")
    if pswd == crt_paswd:
        print("Successfully Login....")
        break
    
    else:
        print("Failed, Try again")
        
'''Write a program to print the square of each number from 1 to 10 using for loop.'''

for i in range(1, 11):
    print(f"{i} squared is {i**2}")

'''Write a program to calculate the sum of even and odd numbers and print them. (numbers from 1 to 50)'''
sum_even = sum(i for i in range(1, 51) if i % 2 == 0)
sum_odd = sum(i for i in range(1, 51) if i % 2 != 0)
print(f"Total Sum of even numbers : {sum_even}")
print(f"Total Sum of odd numbers : {sum_odd}" )

'''Bonus Challenge: Write a program to print the first 10 Fibonacci numbers using for loop. Hint: First 10 Fibanacci numbers are  0,1,1,2,3,5,8,13,21,34'''

a = 0
b = 1
for i in range(10):
    print(a, end=" ")
    a, b = b, a + b
print()
