# Section A: Lambda, map, filter and reduce (10 questions x 2 marks = 20 marks)

# Q1. Write a lambda function that returns the square of a number. Use it to print the square of 6. [2 marks]
# Expected output: 36

# square = lambda x: x ** 2
# print(square(6))  
# Q2. Write a lambda function that takes two numbers and returns their product. Print the result for 4 and 5. [2 marks] 
# Expected output: 20

# product = lambda x, y: x * y
# print(product(4, 5))  

# Q3. Write a lambda function that returns True if a number is even, otherwise False. Test it with 10 and 7 (print both results). [2 marks] 
# Expected output: True False

# check_even = lambda x : x % 2 == 0
# print(check_even(10))
# print(check_even(7))

# Q4. Using map() and lambda, double every number of the list [1, 2, 3, 4, 5] and print the new list. [2 marks] 
# Expected output: [2, 4, 6, 8, 10]

# l = [1, 2, 3, 4, 5]
# doubled = list(map(lambda x: x * 2, l))
# print(doubled)

# Q5. Using map() and lambda, find the length of each word in ["apple", "kiwi", "banana"] and print the list of lengths. [2 marks] 
# Expected output: [5, 4, 6]

# l = ["apple", "kiwi", "banana"]
# len = list(map(lambda x: len(x), l))
# print(len)

# Q6. Using filter() and lambda, print only the even numbers from the numbers 1 to 10. [2 marks] 
# Expected output: [2, 4, 6, 8, 10]

# num = list(range(1, 11))
# even = list(filter(lambda x: x % 2 == 0, num))
# print(even)

# Q7. Using filter() and lambda, print the names that start with the letter 'A' from ["Amit", "Ravi", "Anita", "Sonu"]. [2 marks] 
# Expected output: ['Amit', 'Anita']

# l = ["Amit", "Ravi", "Anita", "Sonu"]
# a_names = list(filter(lambda x: x.startswith('A'), l))
# print(a_names)

# Q8. Using reduce() and lambda, find the sum of the list [10, 20, 30, 40] and print it. [2 marks]
# Expected output: 100

# from functools import reduce
# l = [10, 20, 30, 40]
# sum = reduce(lambda x,y: x + y, l)
# print(sum)

# Q9. Using reduce() and lambda, find the product of the list [1, 2, 3, 4, 5] and print it. [2 marks] 
# Expected output: 120

# from functools import reduce

# l = [1, 2, 3, 4, 5]
# product = reduce(lambda x, y: x * y, l)
# print(product)

# Q10. From the numbers 1 to 10: first use filter() to keep the even numbers, then map() to square them, then reduce() to add them all. Print the final answer. [3 marks] 
# Expected output: 220

# num = list(range(1, 11))
# even = list(filter(lambda x: x % 2 == 0, num))
# squared = list(map(lambda x: x ** 2, even))

# from functools import reduce
# sum = reduce(lambda x, y: x + y, squared)
# print(sum)

# Section B: Ternary Operator (5 questions x 3 marks = 15 marks) 
# Q11. Take a number from the user. Using the ternary operator, print "Positive" if it is 0 or more, otherwise print "Negative". [3 marks] 
# Sample input:-3 
# Expected output: Negative

# num = int(input("Enter a number: "))
# res = "Positive" if num >= 0 else "Negative"
# print(res)

# Q12. Take age from the user. Using the ternary operator, print "Adult" if age is 18 or more, otherwise "Minor". [3 marks] 
# Sample input: 20 
# Expected output: Adult

# age = int(input("Enter your age: "))

# res = "Adult" if age >= 18 else "Minor"
# print(res)

# Q13. Take two numbers from the user (one per line). Using the ternary operator, print the larger number. [3 marks] 
# Sample input: 15 9 
# Expected output: 15

# n1 = int(input("Enter first number: "))
# n2 = int(input("Enter second number: "))

# res =  f"{n1} is larger" if n1 > n2 else f"{n2} is larger"
# print(res)

# Q14. Take marks from the user. Store "Pass" in a variable called result if marks are 35 or more, otherwise "Fail" (use the ternary operator). Print result. [3 marks]
# Sample input: 28 
# Expected output: Fail

# marks = int(input("Enter your marks: "))
# res = "Pass" if marks >= 35 else "Fail"
# print(res)

# Q15. Write a lambda function with a ternary operator that returns "Even" or "Odd". Use map() to apply it on [1, 2, 3, 4, 5] and print the list. [3 marks] 
# Expected output: ['Odd', 'Even', 'Odd', 'Even', 'Odd']

# even_odd = lambda x: "Even" if x % 2 == 0 else "Odd"
# l = [1, 2, 3, 4, 5]
# res = list(map(even_odd, l))
# print(res)

# Section C: Nested Functions (3 questions x 5 marks = 15 marks)
# Q16. Write a function outer(x) that has a nested function inner(y) which returns x + y. outer should return inner. Print the result of outer(10)(5). [5 marks] 
# Expected output: 15


# def outer(x):
#     def inner(y):
#         return x + y
#     return inner

# print(outer(10)(5))

# Q17. Write a function make_multiplier(n) that returns a nested function which multiplies any number by n. Create double (n=2) and triple (n=3), then print double(7) and triple(7). [5 marks] 
# Expected output: 14 21

# def make_multiplier(n):
#     def multiplier(x):
#         return x * n
#     return multiplier

# double = make_multiplier(2)
# triple = make_multiplier(3)

# print(double(7))
# print(triple(7))

# Q18. Write a function sum_of_squares(n) that contains a nested function square(x). Use square() inside to return the sum of squares of 1 to n. Print sum_of_squares(3). [5 marks] 
# Expected output: 14

# def sum_of_squares(n):
#     def square(x):
#         return x ** 2
    
#     return sum(square(i) for i in range(1, n + 1))

# print(sum_of_squares(3))
