# Basic If-Else Problems:

#Name->Anubhav Dubey
#Enrollment No->0157AL231038
#Batch->5
#Batch Time->10:30-12:10
# 1. Check whether a number is positive, negative or zero.
num = int(input("Enter the number you want to check : "))
if num < 0:
    print("The number you entered is a negative number.")
elif num == 0:
    print("The number you entered is zero.")
else:
    print("The number you entered is positive number")






# 2. Check whether a number is even or odd.
num = int(input("Enter the number you want to check : "))
if num % 2 == 0:
    print("The number you entered is an even number.")
else:
    print("The number you entered is an odd number.")






# 3. Check if a given year is a leap year or not.
year = int(input("Enter the year you want to check : "))
if year % 4 == 0:
    if year % 100 == 0:
        if year % 400 == 0:
            print("The year is a Leap Year.")
        else:
            print("The year is not a leap year.")
    else:
        print("The year is a leap year.")
else:
    print("The year is not a leap year.")






# 4. Find the greatest of two numbers.
num1 = int(input("Enter the first number : "))
num2 = int(input("Enter the second number : "))
if num1 > num2:
    print(f"{num1} is greater than {num2}.")
elif num1 < num2:
    print(f"{num2} is greater than {num1}.")
else:print(f"{num1} and {num2} are equal.")






# 5. Check whether a person is eligible to vote.
age = int(input("Enter your age : "))
if age < 18 :
    print("You are not eligible to vote.")
else:
    print("you are eligible to vote.")






# 6. Check whether a given character is vowel or consonant.
vowel = ['a', 'e', 'i', 'o','u']
character = input("Enter the letter you want to check(Do not enter any special characters) : ").lower()
if character in vowel:
    print("The character you entered is vowel character.")
else:
    print("The character you entered is consonant character.")






# 7. Check if a number is divisible by 5.
num = int(input("Enter the number you want to check : "))
if num % 5 == 0 :
    print(f"{num} is divisible by 5.")
else:
    print(f"{num} is not divisible by 5.")






# 8. Check whether the given number is a single-digit, two-digit or more than two-digit number. 
num = abs(int(input("Enter the number you want to check : ")))
if num in range(0,10):
    print("It's a single digit number.")
elif num in range(10,100):
    print("It's a two digit number.")
else:
    print("The number is of more than two digit.")

    



# 9. Check whether a student has passed or failed.
marks = int(input("Enter your marks : "))
if marks >= 40:
    print("Congrats!, you have passed your exam.")
else:
    print("Sorry, you've failed your exam.")

    



# 10. Find whether the entered number is a mutiple of both 3 and 7.
num = int(input("Enter the number you want to check : "))
if num % 3 == 0 and num % 7 == 0:
    print(num, "is divisible by both 3 and 7.")
else:
    print(num, "is not divisible by both 3 and 7")






# Ladder If and Nested If : 

# 1. Find the greatest among three numbers.
num1 = int(input("Enter the first number you want to check : "))
num2 = int(input("Enter the second number you want to check : "))
num3 = int(input("Enter the third number you want to check : "))
if num1 >= num2 and num1 >= num3:
    print(num1, "is the greatest number.")
elif num2 >= num1 and num2 >= num3:
    print(num2, "is the greatest number.")
else:
    print(num3, "is the greatest number.")






# 2. Classify a person based on age:Child(<13), Teenager(13-19), Adult(20-59), Senior(60+).
age = int(input("Enter your age : "))
if age < 13:
    print("You are a child.")
elif age >= 13 and age<=19:
    print("You are a teenager.")
elif age >= 20 and age <= 59:
    print("You are an adult.")
else:
    print("You are a senior.")





# 3. To assign grades based on marks : 90-100 : A, 75-89 : B, 50-74 : C, 35-49 : D, <35 : Fail.
grades = int(input("Enter your marks :"))
if grades >= 90 and grades <= 100:
    print("You have got A grade.")
elif grades >= 75 and grades <= 89:
    print("You have got B grade.")
elif grades >= 50 and grades <= 74:
    print("You have got C grade.")
elif grades >= 35 and grades <= 49:
    print("You have got D grade.")
else:
    print("You are Fail.")





# 4. Check the type of traingle(equilateral, isosceles or scalene) based on sides.
side_a = int(input("Enter the first side of traingle : "))
side_b = int(input("Enter the second side of traingle : "))
side_c = int(input("Enter the third side of traingle : "))
if side_a == side_b == side_c:
    print("It's an equilateral triangle.")
elif side_a == side_b or side_a == side_c or side_c == side_b:
    print("It's an isosceles triangle.")
else:
    print("It's a scalene triangle.")






# 5. Check if a character is uppercase, lowercase, digit or special symbol.
character = input("Enter the character you want to check : ")
if character.isupper():
    print("The character you entered is uppercase.")
elif character.islower():
    print("The character you entered is lowercase.")
elif character.isdigit():
    print("The character you entered is a digit.")
else:
    print("You entered a special character.")






# 6. Calculate electricity bill based on units.
units = int(input("Enter the units of electricity used : "))
if units <= 100:
    print("Total amount to be paid : ", 5 * units)
elif units > 100 and units <= 200:
    print("Total amount to be paid : ", 500 + 7 * (units - 100))
else:
    print("Total amount to be paid : ", 1200 + 10 * (units - 200))






# 7. To determine the largest of four numbers using nested-if.
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))
num4 = int(input("Enter fourth number: "))
if num1 >= num2:
    if num1 >= num3:
        if num1 >= num3:
            largest = num1
        else:
            largest = num4
    else:
        if num3 >= num4:
            largest = num3
        else:
            largest = num4
else:
    if num2 >= num3:
        if num2 >= num4:
            largest = num2
        else:
            largest = num4
    else:
        if num3 >= num4:
            largest = num3
        else:
            largest = num4

print("The largest number is:", largest)





# 8. Check if a given year is a century year and also a leap year.
year = int(input("Enter the year: "))
if year % 100 == 0:  
    if year % 400 == 0:
        print("It is both a century year and a leap year.")
    else:
        print("It is a century year but not a leap year.")
else:
    if year % 4 == 0:
        print("It is a leap year but not a century year.")
    else:
        print("It is neither a leap year nor a century year.")





# 9. To classify BMI Value: Underweight(<18.5), Normal(18.5-24.9), Overview(25-29.9) and obese(30+).
BMI_value = int(input("Enter your BMI value : "))
if BMI_value < 18.5 :
    print("You are underweight.")
elif BMI_value >= 18.5 and BMI_value < 25:
    print("You are Normal.")
elif BMI_value >= 25 and BMI_value < 30:
    print("You are Overweight.")
else:
    print("You are Obese.")

    



# 10. To display the smallest number among three using nested if.
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))
if num1 < num2:
    if num1 < num3:
        smallest = num1
    else:
        smallest = num3
else:
    if num2 < num3:
        smallest = num2
    else:
        smallest = num3

print("The smallest number is:", smallest)






# For Loop Problems.

# 1. To print all Armstrong numbers between 100 and 999.
result = []
for num in range(100, 1000):
    ls = list(str(num))
    ans = int(ls[0]) ** 3 + int(ls[1]) ** 3 + int(ls[2]) ** 3
    if num == ans:
        result.append(num)
print("Armstrong numbers between 100 to 999 are", result)





# 2. To generate and display the first n prime numbers.
n = int(input("Enter how many prime numbers you want : "))
primes = []
num = 2

for _ in range(n):
    for i in range(2, num):
        if num % i == 0:
            break
    else:
        primes.append(num)
    num += 1
    while True:
        for i in range(2, num):
            if num % i == 0:
                break
        else:
            break
        num += 1

print("First", n, "prime numbers are:", primes)




# 3. To display all numbers from 1 to 500 that are divisible by 3, but the sum of their digits should not exceed 10.
result = []
for num in range(1,500):
    if num % 3 == 0:
        sum_of_digits = sum(int(digit) for digit in str(num))
        if sum_of_digits <= 10:
            result.append(num)
print(f"numbers from 1 to 500 that are divisible by 3, but the sum of their digits should not exceed 10 are : {result}")




# 4. To print a pyramid of stars(*) of height n using for loop.
n = int(input("Enter the height of pyramid : " ))
for i in range(0,n):
    spaces = ' ' * (n - i - 1)
    stars = '*' * (2 * i + 1)
    print(spaces + stars + spaces)

    

# 5. To accept a string and check whether it is a pangram using a for loop.
my_string = input("Enter a string: ").lower()
alpha = 'abcdefghijklmnopqrstuvwxyz'
count = 0
for ch in alpha:
    if ch in my_string:
        count += 1
if count == 26:
    print("Pangram")
else:
    print("Not Pangram")





# 6. To print all twin primes between 1 and 100
primes = []
for num in range(2, 101):
    is_prime = True
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        primes.append(num)
for i in range(len(primes) - 1):
    if primes[i + 1] - primes[i] == 2:
        print((primes[i], primes[i + 1]))




# 7. To check whether a number entered by user is Harshad Number.
num = int(input("Enter the number you want to check : "))
sum_of_digits = 0
for digit in str(num):
    sum_of_digits += int(digit)
if num % sum_of_digits == 0:
    print(num, " is a Harshad Number.")    
else:        
    print(num, "is not a Harshad Number.")

    



# 8. To generate pascal's triangle up to n rows.
n = int(input("Enter the no. of rows : "))
for i in range(n):
    value = 1
    for j in range(n - i - 1):
        print(" ", end = "")
    for k in range(i + 1):
        print(value, end = " ")
        value = value * (i - k)//(k + 1)
    print()



# 9. To display sum of the series.
n = int(input("Enter n: "))
sum_sq = 0
for i in range(1, n + 1):
    sum_sq += i * i
print("Sum =", sum_sq)




# 10. To check whether the number entered by user is a happy number.
num = int(input("Enter a number: "))
sum_fact = 0
for digit in str(num):
    f = 1
    for i in range(1, int(digit) + 1):
        f *= i
    sum_fact += f
if sum_fact == num:
    print(num, "is a Strong Number")
else:
    print(num, "is not Strong")





#while loop problem
#1 Reverse a number and check if prime

num = int(input("Enter a number: "))
rev = 0
n = num
while n > 0:
    digit = n % 10
    rev = rev * 10 + digit
    n = n // 10
print("Reverse =", rev)
if rev > 1:
    i = 2
    prime = True
    while i < rev:
        if rev % i == 0:
            prime = False
            break
        i += 1
    if prime:
        print("Prime")
    else:
        print("Not Prime")
else:
    print("Not Prime")




#2 Keep entering numbers until sum of digits > 100
total = 0
while total <= 100:
    num = int(input("Enter a number: "))
    n = num
    while n > 0:
        total += n % 10
        n = n // 10
    print("Current sum of digits =", total)
print("Sum exceeded 100!")




#3 Check Duck number (contains zero but not starting with zero)
num = input("Enter a number: ")
if num[0] == "0":
    print("Not Duck number")
else:
    i = 0
    found = False
    while i < len(num):
        if num[i] == "0":
            found = True
            break
        i += 1
    if found:
        print("Duck number")
    else:
        print("Not Duck number")




#4 Check Happy number
num = int(input("Enter a number: "))
n = num
while n != 1 and n != 4:   # loop until reaches 1 or 4
    sum_sq = 0
    while n > 0:
        digit = n % 10
        sum_sq += digit * digit
        n = n // 10
    n = sum_sq
if n == 1:
    print(num, "is a Happy number")
else:
    print(num, "is Not a Happy number")




#5 Largest Prime Factor
num = int(input("Enter a number: "))
n = num
i = 2
largest = 1
while i <= n:
    if n % i == 0:
        largest = i
        n = n // i
    else:
        i += 1
print("Largest prime factor =", largest)



#6 Accept strings until palindrome entered
while True:
    s = input("Enter a string: ")
    i = 0
    j = len(s) - 1
    pal = True
    while i < j:
        if s[i] != s[j]:
            pal = False
            break
        i += 1
        j -= 1
    if pal:
        print("Palindrome entered! Exiting...")
        break
    else:
        print("Not palindrome, try again.")




#7 Digital root
num = int(input("Enter a number: "))
n = num
while n >= 10:
    sum_d = 0
    while n > 0:
        sum_d += n % 10
        n = n // 10
    n = sum_d
print("Digital root =", n)




#8 Collatz sequence
n = int(input("Enter a number: "))
while n != 1:
    print(n, end=" ")
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
print(1)




#9 Kaprekar number
num = int(input("Enter a number: "))
sq = num * num
s = str(sq)
d = len(str(num))
left = s[:-d]
right = s[-d:]
if left == "":
    left = "0"
if int(left) + int(right) == num:
    print(num, "is a Kaprekar number")
else:
    print(num, "is Not a Kaprekar number")




#10 ATM Simulation
balance = 0
while True:
    print("\nATM Menu:")
    print("1. Check balance")
    print("2. Deposit money")
    print("3. Withdraw money")
    print("4. Exit")
    choice = int(input("Enter choice: "))

    if choice == 1:
        print("Balance =", balance)
    elif choice == 2:
        amt = int(input("Enter amount to deposit: "))
        balance += amt
        print("Deposited successfully")
    elif choice == 3:
        amt = int(input("Enter amount to withdraw: "))
        if amt <= balance:
            balance -= amt
            print("Withdrawn successfully")
        else:
            print("Insufficient balance")
    elif choice == 4:
        print("Thank you! Exiting...")
        break
    else:
        print("Invalid choice")
