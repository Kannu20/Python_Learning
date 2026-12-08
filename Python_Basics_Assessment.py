# Section A: Variables (Q1 to Q8)

# Q1. Create variables for name (string), age (integer), height (float) and is_student (boolean). Print all four values and their types using type().

# name = input("Enter Name = ")
# age = int(input("Enter Age = "))
# height = float(input("Enter Height = "))
# is_student = input("Are you student = ").lower() == "yes"

# print(name)
# print(age)
# print(height)
# print(is_student)

# Q2. Find which of these variable names are valid and which are invalid. Write the reason for every invalid one as a comment: 
# a) student_name   b) 2marks   c) _total   d) my-age 
# e) class  f) Total1   g) first name   h) $price

# a) student_name  - Vaild
# b) 2marks        - Invalid , because we can't start variable with digit
# c) _total        - Vaild
# d) my-age        - Invaild , because hyphen is not allowed
# e) class         - Invalid , because python reserved word not allowed
# f) Total1        - Valid
# g) first name    - Invalid , because space are not allowed
# h) $price        - Invalid , because $ symbol is not allowed

# Q3. Fix all the wrong variable names in this code and run it:
# 1num = 10 
# my-name = "Ravi"
# total marks = 90 
# for = 5

# num1 = 10 
# my_name = "Ravi"
# totalmarks = 90 
# f = 5

# print(num1)
# print(my_name)
# print(totalmarks)
# print(f)

# Q4. Show that Python is case sensitive: create age = 20 and Age = 30, then print both.

# age = 20
# Age = 30
# print(age)
# print(Age)

# Q5. Create a variable x = 10, then change it to x = "Hello", then to x = 3.5. Print the value and type(x) after every change.

# x = 10
# print(x)
# print(type(x))
# x = "Hello"
# print(x)
# print(type(x))
# x = 3.5
# print(x)
# print(type(x))

# Q6. Create a variable, print it, delete it using del, and then print it again. Handle the error using try-except (NameError).

# try:
#     a = 10
#     del(a)
#     print(a)
# except NameError as e:
#     print(e)

# Q7. Take name and age from the user and print a sentence like: Ravi is 20 years old.

# name = input("Enter name = ")
# age = int(input("Enter age = "))

# print(f"{name} is {age} years old")

# Q8. Create a constant-style variable PI = 3.14. Take the radius from the user and print the area of the circle.

# PI = 3.14

# r = int(input("Enter radius = "))

# area = PI * r * r
# print(area)

# Section B: Multiple Assignment of Variables (Q9 to Q15)
# Q9. Assign the same value to three variables in one line (a = b = c = 10). Print all three.

# a = b = c = 10
# print(a)
# print(b)
# print(c)

# Q10. Assign different values to three variables in one line (x, y, z = 1, 2, 3). Print all three.

# x , y, z = 1, 2, 3
# print(x)
# print(y)
# print(z)

# Q11. Assign values of different types in one line: name, age, salary = "Ravi", 20, 25000.5. Print every variable with its type.

# name , age , salary = "Ravi", 20, 25000.5
# print(name)
# print(age)
# print(salary)

# Q12. Swap two variables a = 5 and b = 10 using a third variable. Print before and after.

# a = 5
# b = 10

# print("before swap",a,b)
# c = a

# a = b

# b = c

# print("after swap", a,b)

# Q13. Swap two variables a = 5 and b = 10 using Python's one-line multiple assignment. Print before and after.

# a = 5
# b = 10

# print("before swapping: ", a, b)

# a, b = b, a

# print("after swapping: ", a, b)

# Q14. Take a list [10, 20, 30] and unpack it into three variables a, b, c in one line. Print them.

# l = [10, 20, 30]

# a, b, c = l

# print(a, b, c)

# Q15. Unpack first, *rest = [1, 2, 3, 4, 5] and print first and rest. Then try a, b = [1, 2, 3] and handle the ValueError using try-except.

# first, *rest = [1, 2, 3, 4, 5]
# print(first)
# print(rest)

# try:
#     a, b = [1,2,3]
# except ValueError as e:
#     print(e)

# Section C: Keywords (Q16 to Q20)
# Q16. Print all the keywords of Python and the total count using the keyword module.

# import keyword

# print("Python Keywords:", keyword.kwlist)
# print("Total Keywords:", len(keyword.kwlist))

# Q17. Take a word from the user and check whether it is a keyword using keyword.iskeyword(). Print "Keyword, cannot be used as a variable name" or "Valid variable name". Test with if, while and name.

# import keyword
# word = input("Enter word = ")

# if keyword.iskeyword(word):
#     print("Keyword, cannot be used as a variable name")
# else:
#     print("Valid variable name")

# Q18. Try to use a keyword as a variable name (for example class = 10). Write the error you get as a comment. Then rename the variable so the program works.

# we got syntax error because class is keyword we can't make it variable
# class1 = 10
# print(class1)

# Q19. Check each word of this list using a loop and print whether it is a keyword. Write as a comment which ones are surprising (hint: print, True, true): words = ["if", "print", "True", "true", "None", "def", "Class"]

# import keyword
# words = ["if", "print", "True", "true", "None", "def", "Class"]

# for i in words:
#     if keyword.iskeyword(i):
#         print(i, "is a keyword")
#     else:
#         print(i, "is not keywrod")
        
# print is function not keyword
# True is keyword but true is not
# class is keyword but Class is not

# Q20. Take a letter from the user and print all the Python keywords that start with that letter.

# import keyword

# letter = input("Enter letter = ")

# for i in keyword.kwlist:
#     if i.startswith(letter):
#         print(i)

# Section D: Operators (Q21 to Q31)

# Q21. Take two numbers from the user and print the result of all arithmetic operators: +, -, *, /, //, %, **.

# num1 = int(input('Enter num1 = '))
# num2 = int(input('Enter num2 = '))

# print(num1 + num2)
# print(num1 - num2)
# print(num1 * num2)
# print(num1 / num2)
# print(num1 // num2)
# print(num1 ** num2)

# Q22. Take two numbers from the user and print the result of all comparison operators: ==, !=, >, <, >=, <=.

# num1 = int(input('Enter num1 = '))
# num2 = int(input('Enter num2 = '))

# print(num1 == num2)
# print(num1 != num2)
# print(num1 > num2)
# print(num1 < num2)
# print(num1 <= num2)
# print(num1 >= num2)

# Q23. Take an age from the user. Using logical operators (and, or, not), check whether the age is between 18 and 60 and print True or False.

# age = int(input("Enter age = "))

# if age > 18 and age < 60:
#     print("True")
# else:
#     print("False")

# Q24. Start with x = 10. Use the assignment operators +=, -=, *=, /=, //=, %=, **= one after another and print x after each step. 

# x = 10
# x += 10
# print(x)
# x -= 10
# print(x)
# x *= 10
# print(x)
# x /= 10
# print(x)
# x //= 10
# print(x)
# x %= 10
# print(x)
# x **= 10
# print(x)
# Q25. Create a list [10, 20, 30, 40]. Take a number from the user and check whether it is present using the membership operators in and not in.
# l = [10, 20, 30, 40]
# num = int(input("Enter num = "))

# if num in l:
#     print("True")
# else:
#     print("False")

# if num not in l:
#     print("True")
# else:
#     print("False")

# Q26. Create a = [1, 2, 3], b = [1, 2, 3] and c = a. Compare them using the identity operators is and is not, and also with ==. Write why a is b is False as a comment.

a = [1, 2, 3]
b = [1, 2, 3]
c = a


# print(a == b)
# print(a == c)
# print(b == c)


# print(a is b)
# print(a is c)
# print(b is c)

# print(a is not b)
# print(a is not c)
# print(b is not c)


# a is b return false because both list have the same values but diff. object in memory

# Q27. Take two numbers and print the result of the bitwise operators &, |, ^, <<, >>. 
# num1 = int(input("Enter num1 = "))
# num2 = int(input("Enter num2 = "))
# print(num1 & num2)
# print(num1 | num2)
# print(num1 ^ num2)
# print(num1 << num2)
# print(num1 >> num2)
# Q28. Take a number from the user and find whether it is even or odd using the % operator.
# num1 = int(input("Enter num1 = "))

# if num1 % 2 == 0:
#     print("it is even")
# else:
#     print("it is odd")
# Q29. Take principal, rate and time from the user and calculate the simple interest using arithmetic operators.

# P = int(input("Enter P = "))
# R = int(input("Enter R = "))
# T = int(input("Enter T = "))

# SI = (P*R*T)/100
# print(SI)

# Q30. Find the output of the following expression by hand first, then run it. Then add brackets to change the answer. Write a comment on operator precedence: result = 10 + 5 * 2 ** 2 // 3

# output will be 16 because power have first priority in it then floor division then multiply then addition
# result = 10 + 5 * 2 ** 2 // 3
# print(result)

# if we add bracket then firstly bracket will execute

# result = (10 + 5) * 2 ** 2 // 3
# print(result)

# Q31. Take three numbers from the user and find the largest of them using comparison and logical (and) operators.

# num1 = int(input("Enter num1 = "))
# num2 = int(input("Enter num2 = "))
# num3 = int(input("Enter num3 = "))

# if num1 > num2 and num1 > num3:
#     print("num1 is greater")
    
# elif num2 > num3:
#     print("num2 is greater")
    
# else:
#     print("num3 is greater")


# Section E: Type Casting (Q32 to Q40)

# Q32. Take two numbers using input() and print their sum. First without type casting (observe the output), then with int(). Write what you observe as a comment.

# num1 = input("Enter num1 = ")
# num2 = input("Enter num2 = ")

# num1 = int(input("Enter num1 = "))
# num2 = int(input("Enter num2 = "))

# sum = num1 + num2
# print(sum)

# if i don't use type casting so both numbers are treated as a string and they concate eg. num1 = "10" , num2 = "12" num1 and num2 is treated like this their sum will be 1112 

# Q33. Convert the following and print the type of each result: 
# a) int("100")   b) float("3.5")   c) str(50)
# d) int(9.99)    e) float(10)

# a = int("100")
# print(a, type(a))

# b = float("3.5")
# print(b, type(b))

# c = str(50)
# print(c, type(c))

# d = int(9.99)
# print(d, type(d))

# e = float(10)
# print(e, type(e))

# Q34. Convert these values to bool and print the results. Write which values give False as a comment: 0, 1, "", "Hello", [], [1, 2], 0.0, None

# print(bool(0)) # 0 give false
# print(bool(1)) 
# print(bool("")) # "" give false
# print(bool("Hello")) 
# print(bool([])) # [] give false
# print(bool([1,2]))
# print(bool(0.0)) # 0.0 give false
# print(bool(None)) # None will give false

# Q35. Convert the string "Python" into a list, a tuple and a set using list(), tuple() and set(). Print the results.

# s = "Python"
# print(type(s))

# s = list(s)
# print(s)
# print(type(s))

# s = tuple(s)
# print(s)
# print(type(s))

# s = set(s)
# print(s)
# print(type(s))

# Q36. Convert the list ["1", "2", "3"] into a list of integers using a loop. Then convert the list [1, 2, 3] into a tuple and a set.

# a = ["1", "2", "3"]

# result = []

# for i in a:
#     result.append(int(i))

# print(result)

# Q37. Run int("3.5") and observe the error. Write the error as a comment and fix it using int(float("3.5")).

# print(int("3.5"))

# It will give ValueError: invalid literal for int() with base 10: '3.5' because we can't convert string in floating format into int

# print(float("3.5"))

# Q38. Convert the number 25 into binary, octal and hexadecimal using bin(), oct() and hex(). Also convert the string "1010" from binary to decimal using int("1010", 2).

# num = 25
# print(bin(num))
# print(oct(num))
# print(hex(num))

# print(int("1010",2))

# Q39. Convert the number 65 into a character using chr() and the character "A" into its number using ord().

# num = 65

# chr = chr(num)
# print(chr)

# ord = ord(chr)
# print(ord)

# Q40. Take name, age and salary from the user using correct type casting (str, int, float). Add a 10% bonus to the salary and print a proper sentence. Handle wrong input using try-except (ValueError).

try:
    name = input("Enter name = ")
    age = int(input("Enter age = "))
    salary = float(input("Enter salary = "))
    
    bonus = salary * 10/100
    total = salary + bonus
    print(f"{name} is {age} years old and his salary is {salary}")
    
except ValueError as msg:
    print(msg)