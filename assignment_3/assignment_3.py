#Part 1: Function 
#1.Write a function named “Greetings” that takes user’s name and print greeting.

# 1. Greetings Function

def greeting(name):
    
    print(f"Welcome to SMIT training centre {name}")
name =str(input("Enter Your Name For Registration : "))   
greeting(name)

# 2. Positive, Negative or Zero

def checkNumber(num):
    if num > 0:
        print(f"{num} is Positive Number")
    elif num < 0:
        print(f"{num} is Negative Number")
    else:
        print("Zero Number")
num =int(input("Enter Check Number : "))
checkNumber(num)

# 3. Larger of Two Numbers

print("Check Larger Number between 2 values : ")
def largeNumber(a, b):

    if a > b:
        print(f"Large Number is {a}")
    else:
        print(f"Large Number is {b}")

a = int(input("Value Number : "))
b = int(input("Value Number : "))
largeNumber(a,b)

# 4. Largest of Three Numbers

print("Check Larger Number between 3 values :")
def largeN(a, b, c):

    if a > b:
        print(f"Large Number is {a}")
    elif b > c:
        print(f"Large Number is {b}")

    elif c > b and c > a:
        print(f"Large Number is {c}")
a = int(input("Value Number : "))
b = int(input("Value Number : "))
c = int(input("Value Number : "))

largeN(a,b,c)


# 5. Age Checking Category

def age_check(age):
    if age < 18:
        print(f"You are Minor Citizen")
    elif 18 <= age < 60:
        print(f"You are Adult Citizen")
    else:
        print(f"You are Senior Citizen")
age = int(input("Enter your age : "))
age_check(age)

# 6. Check Even or Odd Number

def even_odd(num):
    if num % 2 == 0:
        print(f"Even Number")
    else:
        print(f"Odd Number")
num = int(input("Enter Number Check For Prime or Odd Number : "))
even_odd(num)

# 7. Check Square Number

def square_number(num):
    print(f"Square Number of {num} = ",num ** 2)
num = int(input("Enter Number for square : "))
square_number(num)

# 8. Area & Circumference of Circle


def circle_circumfer(radius):
    area = 3.14 * radius**2
    circumference = 2 * 3.14 * radius
    print(f"Total area of circle is : {area} ")
    print(f"Total area of circumference is : {circumference} ")
radius = int(input("Enter Number of Radius : "))    
circle_circumfer(radius)

# 9. Check Score Pass or Fail

def check_score(score):
    if score > 60:
        print(f"Your score is : {score},You are Passed")
    else:
        print(f"Your score is : {score},You are Failed")
score = int(input("Enter your score : "))    
check_score(score)

# 10.Check Prime Number or Not
print("Check Prime Number :")
def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True
num = int(input("Check Number for Prime : "))
print(is_prime(num))
# 11. Factorial using Recursion

num = int(input("Enter a factorial number: "))

def factorial(n):
    if n > 0:  
        result = n * factorial(n-1)
        print(result)
    else:
        result = 1

    return result

fact = factorial(num)
print(f"Factorial of {num}! = {fact}")


# PART 2: Data Structures (List)

# 1. Print Student Data 


student = ["Faheem", 23, "AI and Data Science", True]
for item in student:
    print(item)

# 2. Separate strings, numbers, booleans
student = [23,87,True,False,"Faheem","Tahir"]
string = []
number = []
booles = []
for item in student:
    if isinstance(item, str):
        string.append(item)
    elif isinstance(item,int):
        number.append(item)
    elif isinstance(item,bool):
        booles.append(item)
print(f"String Values is = {string}")
print(f"Integer Values is = {number}")
print(f"Booleans Values is = {booles}")

# 3. Fruit List
fruits = ["apple", "raspberry", "pineapple", "cherry"]

# a. Check apple presence
if "apple" in fruits:
    print("Apple found at index:", fruits.index("apple"))
# b. Replace raspberry and pineapple with orange
fruits[1:3] = ["orange"]
# c. Insert apricot at index 2
fruits.insert(2, "apricot")
# d. Extend with vehicles
fruits.extend(["car", "bike", "aeroplane"])
print(fruits)
# 4. First & Second Best Scores
scores_list = [40, 89, 90, 89, 23, 90, 50]
uni_scores = list(set(scores_list))
uni_scores.sort(reverse=True)
first_best, second_best = uni_scores[0], uni_scores[1]
print(scores_list)
# 5. Numbers List
nums = [32, 54, 66, 11, 77, 10, 90]
# a. Remove < 20
nums = [n for n in nums if n >= 20]
# b. Sort ascending & descending
asc = sorted(nums)
desc = sorted(nums, reverse=True)
# c. Average
average = sum(nums) / len(nums)
print(nums)

# 6. Gadgets List
gadgets = ["Mobile", "Laptop", 10.0, "Marker", 3, 10, "Speakers", "Camera", 310.25]
string_list = []
number_list = []
for i in gadgets:
    if isinstance(i,str):
       string_list.append(i)
    elif isinstance(i,float):
       number_list.append(i)
# b. Sort string ascending & descending
string_asc = sorted(string_list)
string_desc = sorted(string_list, reverse=True)
# c. Sort strings by length
string_by_length = sorted(string_list, key=len)
# d. Sort numbers ascending & descending
num_asc = sorted(number_list)
num_desc = sorted(number_list, reverse=True)
print(f"String List is : {string_list} ")
print(f"Number List is : {number_list}")

