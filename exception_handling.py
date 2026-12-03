# print(age)

# print([10, 20][4])
# d = {2: 12}
# print(d["name"])
# s = 10
# print(s.append(5))

# for i in range:
# print(i)

# try:
#     age = int(input("enter age = "))
#     print("Your age is",age)
# except ValueError as msg:
#     print(msg)

# try:
#     n = [10, 20, 30]
#     print(n[5])
# except IndexError:
#     print("Invalid index, use correct index range")

# try:
#     a = int(input("a = "))
#     b = int(input("b = "))
#     c = a/b
#     print(c)
# except IndentationError as msg:
#     print(msg)
    
# finally:
#     print("something went wrong")

# try:
#     print(10/0)
#     print("try block")
# except:
#     print("")
# finally:
#     print("")

# try:
#     print("outer try")


# try:
#     print(10/0)
#     print("statement - 1")
# except ValueError as msg:
#     print("statement 2")
    
# print("statement 3")

# try:
#     balance = 5000
#     withdraw = int(input("Enter amount to withdraw = "))
#     if withdraw > balance:
#         raise Exception("Insufficient balance")
#     elif withdraw < 0:
#         raise Exception("Invalid amount")
#     else:
#         print("Remaining balance = ", balance - withdraw)
    
# except Exception as msg:
#     print(msg)
    
# finally:
#     print("thanks for visiting")

# class TooYoungException(Exception):
#     def __init__(self, msg):
#         super().__init__(msg)
#         self.msg = msg

# class TooOldException(Exception):
#     def __init__(self, msg):
#         super().__init__(msg)
#         self.msg = msg

# try:       
#     age = int(input("Enter your age = "))
#     if age < 18:
#         raise TooYoungException("You are too young to vote")
#     elif age > 70:
#         raise TooOldException("You are too old to vote")
#     else:
#         print("You are eligible to vote")
        
# except (TooYoungException, TooOldException) as msg:
#     print(msg)

a = int("Abc")