# Q1. Write a program with a syntax error. Then write the corrected version.
# x = 10
# if x > 2
#     print("Hello")

# Corrected version:
# if x > 2:
#     print("Hello")

# Q2. Write a program that causes a runtime error (for example, 10 / 0). What happens to the lines after the error?

# l = [1, 2, 3]
# print(l[5])  

# Q3. Write a program with a logical error. For example, it should find the average of two numbers but gives the wrong answer. Then fix it.

# def avg(a, b):
#     c = a + b / 2
#     print(c)

# avg(10,20) # avg should be 15 but it give wrong ans



# def avg(a, b):
#     c = (a + b) / 2
#     print(c)

# avg(10,20)

# Q4. Write a program that terminates successfully. Then write one that terminates unsuccessfully because of an unhandled error. Add a print statement at the end of both programs and note whether it runs.

# try:
#     print(10/0)
# except ZeroDivisionError as msg:
#     print(msg)
# print("Program Terminate Successfully")

# try:
#     print(10/0)
# except ValueError as msg:
#     print(msg)
# print("Program Terminate Unsuccessfully")

# Q5. Take two numbers from the user and divide them. Handle ZeroDivisionError using try-except.


# try:
#     num1 = int(input("num1 = "))
#     num2 = int(input("num2 = "))
#     print(num1/num2)

# except ZeroDivisionError as msg:
#     print(msg)

# Q6. Take an integer from the user and print its square. Handle ValueError if the user enters text.


# try:
#     num1 = int(input("num1 = "))
#     print(num1**2)

# except ValueError as msg:
#     print(msg)

# Q7. Create a list [10, 20, 30]. Take an index from the user and print that element. Handle IndexError.

# l = [10, 20, 30]


# try:
#     print(l[5])
# except IndexError as msg:
#     print(msg)

# Q8. Create a dictionary {"name": "Ravi", "age": 20}. Take a key from the user and print its value. Handle KeyError.

# d = {"name": "Ravi", "age": 20}

# try:
#     print(d["a"])

# except KeyError as msg:
#     print("Key error is generated",msg)

# Q9. Ask the user for a file name and print its content. Handle FileNotFoundError.

# Pending

# Q10. Write a program with multiple except blocks (ZeroDivisionError, ValueError) for dividing two numbers taken from the user.

# try:
#     num1 = int(input("num1 = "))
#     num2 = int(input("num2 = "))
#     print(num1/num2)

# except ZeroDivisionError as msg:
#     print(msg)
    
# except ValueError as msg:
#     print(msg)

# Q11. Use except Exception as e: to catch any error while converting input to int. Print the error message using e


# try:
#     s = int(input('enter = '))
#     print(s)
# except Exception as e:
#     print(e)

# Q12. Write code that shows three predefined exceptions of your choice (for example TypeError, IndexError, NameError). Handle each one in a separate try-except.

# try:
#     print(s)
# except NameError as msg:
#     print(msg)


# try:
#     print("s" + 2)
# except TypeError as msg:
#     print(msg)

# s = []

# try:
#     print(s[1])
# except IndexError as msg:
#     print(msg)

# Q13. Write a program using try-except-finally that divides two numbers. Print "Program finished" in finally. Show that it runs whether or not an error occurs.

# try:
#     num1 = int(input("num1 = "))
#     num2 = int(input("num2 = "))
#     print(num1 / num2)
# except Exception as msg:
#     print(msg)
# finally:
#     print("Program finished")   


# Q14. The following code has a problem. Fix the order of the except blocks and explain why using a comment (hint: the Exception super class):


# try:
#   print(10 / 0) 
  
# except ZeroDivisionError:    
#   print("Divide by zero")
  
# except Exception:       
#   print("General error") 
  
# Exception is super class which will handle all the error and in try block there is a specific error which is zero division error if we place super class exception before specific exception than specific exception never execute.

# Q15. Write a nested try-except-finally program. The inner try takes an integer input (handle ValueError). The outer try divides 100 by that number (handle ZeroDivisionError). Add a finally in both blocks.

# try:
#     try:
#         num = int(input("Enter num = "))
#     except ValueError as msg:
#         print(msg)
#     finally:
#         print("Inner finally")
    
#     print(100 / num)
# except ZeroDivisionError as msg:
#     print(msg)
# finally:
#     print("Outer Finally")

# Q16. Write a nested try-except where the inner except does not match the error, so the outer except handles it. Print messages to show the flow.

# try:
#     print("Outer try")
    
#     try:
#         print("Inner try")
#         print(10/0)
        
#     except IndexError as msg:
#         print(msg)
    
# except ZeroDivisionError as msg:
#     print(msg)
    

# Q17. Write a program that prints "Hello", then calls os._exit(0) inside a try block that has a finally block printing "Finally". Is "Finally" printed? Write the answer as a comment.

# import os
# try:
#     print("Hello")
#     os._exit(0)
# finally:
#     print("Finally")

# Q18. Create a user-defined exception InvalidAgeError. Take age from the user and raise this exception if the age is below 18. Handle it using try-except.

# class InvalidAgeError(Exception):
#     def __init__(self, age):
#         self.age = age
        
# try:
#     age = int(input("Enter age = "))
#     if age < 18:
#         raise InvalidAgeError("Age must be greater than 18")
#     else:
#         print("valid age")
    
# except InvalidAgeError as msg:
#     print(msg)

# Q19. Create a customized exception WeakPasswordError with its own __init__ method that accepts a message. Raise it if the password has fewer than 8 characters, and print the message in the except block.
# Q1. Write a program with a syntax error. Then write the corrected version.
# x = 10
# if x > 2
#     print("Hello")

# Corrected version:
# if x > 2:
#     print("Hello")

# Q2. Write a program that causes a runtime error (for example, 10 / 0). What happens to the lines after the error?

# l = [1, 2, 3]
# print(l[5])  

# Q3. Write a program with a logical error. For example, it should find the average of two numbers but gives the wrong answer. Then fix it.

# def avg(a, b):
#     c = a + b / 2
#     print(c)

# avg(10,20) # avg should be 15 but it give wrong ans



# def avg(a, b):
#     c = (a + b) / 2
#     print(c)

# avg(10,20)

# Q4. Write a program that terminates successfully. Then write one that terminates unsuccessfully because of an unhandled error. Add a print statement at the end of both programs and note whether it runs.

# try:
#     print(10/0)
# except ZeroDivisionError as msg:
#     print(msg)
# print("Program Terminate Successfully")

# try:
#     print(10/0)
# except ValueError as msg:
#     print(msg)
# print("Program Terminate Unsuccessfully")

# Q5. Take two numbers from the user and divide them. Handle ZeroDivisionError using try-except.


# try:
#     num1 = int(input("num1 = "))
#     num2 = int(input("num2 = "))
#     print(num1/num2)

# except ZeroDivisionError as msg:
#     print(msg)

# Q6. Take an integer from the user and print its square. Handle ValueError if the user enters text.


# try:
#     num1 = int(input("num1 = "))
#     print(num1**2)

# except ValueError as msg:
#     print(msg)

# Q7. Create a list [10, 20, 30]. Take an index from the user and print that element. Handle IndexError.

# l = [10, 20, 30]


# try:
#     print(l[5])
# except IndexError as msg:
#     print(msg)

# Q8. Create a dictionary {"name": "Ravi", "age": 20}. Take a key from the user and print its value. Handle KeyError.

# d = {"name": "Ravi", "age": 20}

# try:
#     print(d["a"])

# except KeyError as msg:
#     print("Key error is generated",msg)

# Q9. Ask the user for a file name and print its content. Handle FileNotFoundError.

# Pending

# Q10. Write a program with multiple except blocks (ZeroDivisionError, ValueError) for dividing two numbers taken from the user.

# try:
#     num1 = int(input("num1 = "))
#     num2 = int(input("num2 = "))
#     print(num1/num2)

# except ZeroDivisionError as msg:
#     print(msg)
    
# except ValueError as msg:
#     print(msg)

# Q11. Use except Exception as e: to catch any error while converting input to int. Print the error message using e


# try:
#     s = int(input('enter = '))
#     print(s)
# except Exception as e:
#     print(e)

# Q12. Write code that shows three predefined exceptions of your choice (for example TypeError, IndexError, NameError). Handle each one in a separate try-except.

# try:
#     print(s)
# except NameError as msg:
#     print(msg)


# try:
#     print("s" + 2)
# except TypeError as msg:
#     print(msg)

# s = []

# try:
#     print(s[1])
# except IndexError as msg:
#     print(msg)

# Q13. Write a program using try-except-finally that divides two numbers. Print "Program finished" in finally. Show that it runs whether or not an error occurs.

# try:
#     num1 = int(input("num1 = "))
#     num2 = int(input("num2 = "))
#     print(num1 / num2)
# except Exception as msg:
#     print(msg)
# finally:
#     print("Program finished")   


# Q14. The following code has a problem. Fix the order of the except blocks and explain why using a comment (hint: the Exception super class):


# try:
#   print(10 / 0) 
  
# except ZeroDivisionError:    
#   print("Divide by zero")
  
# except Exception:       
#   print("General error") 
  
# Exception is super class which will handle all the error and in try block there is a specific error which is zero division error if we place super class exception before specific exception than specific exception never execute.

# Q15. Write a nested try-except-finally program. The inner try takes an integer input (handle ValueError). The outer try divides 100 by that number (handle ZeroDivisionError). Add a finally in both blocks.

# try:
#     try:
#         num = int(input("Enter num = "))
#     except ValueError as msg:
#         print(msg)
#     finally:
#         print("Inner finally")
    
#     print(100 / num)
# except ZeroDivisionError as msg:
#     print(msg)
# finally:
#     print("Outer Finally")

# Q16. Write a nested try-except where the inner except does not match the error, so the outer except handles it. Print messages to show the flow.

# try:
#     print("Outer try")
    
#     try:
#         print("Inner try")
#         print(10/0)
        
#     except IndexError as msg:
#         print(msg)
    
# except ZeroDivisionError as msg:
#     print(msg)
    

# Q17. Write a program that prints "Hello", then calls os._exit(0) inside a try block that has a finally block printing "Finally". Is "Finally" printed? Write the answer as a comment.

# import os
# try:
#     print("Hello")
#     os._exit(0)
# finally:
#     print("Finally")

# Q18. Create a user-defined exception InvalidAgeError. Take age from the user and raise this exception if the age is below 18. Handle it using try-except.

# class InvalidAgeError(Exception):
#     def __init__(self, age):
#         self.age = age
        
# try:
#     age = int(input("Enter age = "))
#     if age < 18:
#         raise InvalidAgeError("Age must be greater than 18")
#     else:
#         print("valid age")
    
# except InvalidAgeError as msg:
#     print(msg)

# Q19. Create a customized exception WeakPasswordError with its own __init__ method that accepts a message. Raise it if the password has fewer than 8 characters, and print the message in the except block.

# class WeakPasswordError(Exception):
#     def __init__(self, message):
#         self.message = message
        
# try:
#     password = input("Enter password = ")
    
#     if len(password) < 8:
#         raise WeakPasswordError("Weak Password")
    
#     else:
#         print("Strong Paasword")

# except WeakPasswordError as e:
#     print(e.message)

# Q20. Create a mini ATM program: define the custom exceptions InvalidPinError (PIN is not 1234) and InsufficientBalanceError (amount is more than the balance). Use try-except-finally and print "Thank you for using ATM" in finally.

# class InvalidPinError(Exception):
#     def __init__(self, message):
#         self.message = message
        
# class InsufficientBalanceError(Exception):
#     def __init__(self, message):
#         self.message = message
        

# try:
#     balance = int(input("Enter Balance = "))
#     amount = int(input("Enter Amount = "))
#     pin = int(input("Enter Pin = "))
    
#     if pin != 1234:
#         raise InvalidPinError("This Pin Is Invalid, Please Enter Valid Pin Number")
#     else:
#         print("Pin Is Correct")
        
#     if balance < amount:
#         raise InsufficientBalanceError("Your Balance Is Insufficient")
#     else:
#         print("Enough Balance")
#         balance -= amount
#         print("Withdrawal Successful")
#         print("Remaining Balance =", balance)
    
# except (InsufficientBalanceError, InvalidPinError) as e:
#     print(e)
    
    
# finally:
#     print("Thank you for using ATM")