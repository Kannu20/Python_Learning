# # l = [10,20,30,40,50,60]

# # for items in l:
# #     print(items) 
    
# for i in range(0,10,2):
#     print(i)
    
# # Pattern 
    
# for i in range(1, 6):
#     print("*" * i)
    
# # for i in range(1,11):
# #     print(3 * i)

# for i in range(13 , 131, 13):
#     print(i)
    
# m = [10, 20, " " , 30,40]

# for j in m:
#     print(j)
    
    
# num = [1,2,3,4,5]
# dict = {1 : 'apple', 2: 'kannu', 3 : 'kiwi', 4 : 'banana'}

# for n in num:
#     print(n)
#     for d in dict:
#         print(dict)
        
# k = 0

# while k < 10:
#     # k = k + 1 
#     # print(k)
#     if k == 5:
#         break
#     print(k)
#     k += 1
    
    
# # wap to print table of given no.
#  by using for loop
# j = int(input("Enter value: "))

# for i in range(1, 11):
#     print(i * j)

# by using while loop
# num = int(input("enter a no. : "))
# i = 1
# while i <= 10:
#     print(num, "x" , i , "=" , num*i)
#     i = i+1
    
# # wap to print the sum of n numbers

# by using for loop
# n = int(input("enter a value: "))
# sum=0
# for i in range(n+1):
#     sum=sum+i
#     print("sum of first",n,"numbers:",sum)
    
# by using while loop

# n = int(input("Enter a value: "))
# i = 1
# total = 0

# while i <= n:
#     total = total + i
#     i = i + 1

# print("Sum =", total)

# i = 0
# while i < n:
#     print(i)
#     i += n
    
# i=int(input("Enter num1:"))
# j=int(input("Enter num2:"))
# if i>j:
#     print(i,"is greater than",j)
# else:
#     if i<j:
#         print(i,"is less than ",j)
#     else:
#         print(i,"is equal to",j)
        

# numlist=[1,2,3]
# charlist=['a','b']
# for n in numlist:
#     print(n)
#     for c in charlist:
#         print(c)
        
# s = 'Rajat'

# print(s[4:1])
# print(s[:3])
# print(s[1:])
# print(s[0:5:2])
# print(s[::])

# s1 = 'python is very easy language is follow oop'
# s2 = 3
# print((s1 + " ")*s2)

# s3 = s1.split(" ")
# s4 = s1.find("is")
# print(s4)
# print(s3)

# # max split
# s5 = s1.split(" ", 2)
# print(s5)

# s6 = s1.title() # Capitalize every word of every letter
# print('title s1: ', s6)

# s10 = "MY NAme is KANisHaK"
# print(s10.title()) # if any letter of the is capital rather than 1st word then it will convert into lower case
# s8 = s1.capitalize() #it will capitalize the first character
# print(s8)

# print(s10.upper()) # Capitialize the whole string
# print(s10.lower()) # Convert all string into the smaller case

# print(s10.swapcase()) # It will reverse the word format , if it will captial then it convert into lower if it is lower then it convert into capital

# substring = 'is'
# s9 = s1.count(substring) # it will print value of part of the string that how many times it will come
# print(s9)
# substring1 = 'x'
# s11 = s1.count(substring1) # if the word is not present then it print 0
# print(s11) 

# s12 = s1.replace("easy", "simple") 
# print(s12)

# s13 = s1.join(['rat', 'cow'])
# print(s13)
# i = 0
# while i <= 10:
#     i = i+1
#     if i == 5:
#         continue
#     print(i,end=" ")

# s1 = "Kanishak Todwal"
# s2 = s1.join(['My ',' name ', ' is ' , ' i am student '])
# print(s2)
# s1 = "Hello Kanishak How are you"
# print(s1.split('a'))

# s2 = ' My name is '
# print(s2.join(["Hello ",' kanishak']))

# s3 = "K a n i s h a k"
# s4 = s2.join(s3)
# print(s4)

# print(s2.strip())

# s11 = "Kanishak"
# s12 = "Kanishak Todwal"

# s13 = s11 == s12
# print(s13)

# s = "hello"
# s = s.upper()
# print(s)

# String reverse

# s= " ".join(reversed(["hello","kanishak"]))
# print(s)

# s = "hello kanishak"
# s1 = s.split(" ")
# s3 = s1.sort()
# print(s3)
# # print(" ".join(s))

# a = "  hello"
# b = "hello  "

# a1 = a.strip()
# b1 = b.strip()

# print(a1)
# print(b1)

# print(a1 == b1)


# a = "kanishak"
# print(len(a))

# a = len(a)
# print(a)


# print(len(a)) # here error come because integer in stored in a  so that's why it will give error

# a = '12345'
# print(a)

# a1 = 'KannU'
# print(a1.isalpha())

# wap to print each word of the character in reverse order in the string

# s = input("Enter a string: ")

# words = s.split()
# print(words)
# for word in words:
    
#     reverse_word = word[::-1]
    
#     print(reverse_word, end=" ")

# wap a program to print even no. of character or odd no. character take the input from the user and print the outputl

# a = "Python is very easy is language"
# a1 = a.split(" ")
# print(a1)
# a1.sort()
# print(a1)
# a2 = " ".join(a1)
# print(a2)

# print(a2[::-1]) 

# a1 = a.find("s")
# print(a1)
# a2 = a.index("i")
# print(a2)

# a6 = a.rindex("is")
# print(a6)

# l = [10, 20, ['a','b','c'], 30, 40]
# print(l[-3][-3:-1]) # here -3 is the index of the list and -3:-1 is the index of the sublist

# print([2,3][1]) # here 2 is the index of the list and 0 is the index of the sublist

# l.extend([50, 6])
# print(l)

# l.pop()
# print(l)

# l[1] = 25  # Replace the element at index 1 with 25
# print(l) 


# print([[2,[3,4,6]],3,4][0][1][2])

# l.append('R')
# print(l)

# s = [1,2,3,4]

# s.append([2,4,'t'])
# print(s)

# s.extend([2,4,'t'])
# print(s)

# s.remove('t')
# # print(s.remove('t')) # it will give none because remove function does not return any value
# print(s)

# s[4].remove('t')

# print(s)

# f = [3,2,4,1,5,7,24,3]
# # f.sort(reverse=True)
# print(f)
# #  Deep copy of list
# f1 = f.copy()
# print("copy list: ",f1)

# f1.append(100)
# print("Deep copy: ",f1)
# print("Original list: ",f)

# # Shallow copy of list
# f2 = f
# f2.append(200)
# print("Shallow copy: ",f2)
# print("Original list: ",f)

# f2.pop(2)
# print("After popping element at index 2: ",f2)
# print("Original list after popping from shallow copy: ",f)

# f.append(300)
# print("After appending 300 to original list: ",f)
# print("Shallow copy after appending to original list: ",f2)
# # l.extend([50, 60])
# # print(l)
# # l.extend((90, 80))
# # print(l)

# # l.extend({'a': 1, 'b': 2})
# # print(l)

# # l.extend({1, 'y', 'z'})
# # print(l)

# # l1 = [1, 2, 3]
# # l2 = [4, 5, 6]
# # l3 = l1 + l2
# # print(l3)  2

# # f = f.index(100)
# # print(f)

# l5 = range(10,40)
# print(list(l5))

# l4 = (1,3,4,2,3,5)
# l6 = (1,3,4,2,3,5)
# # l6 = (9,20,60,32,64,23)

# print(sum(l4,6))


# w = [10,10,10,30,40,50,30,60]

# w1 = w.count(10) # it will count the no. of 10 in the list
# print(w1)
# print(w.count(30)) 

# l = [10,20,10,"Kanishak",'Om']
# print(l.index("Om")) 


# t  = (1,2,3,4,5,6,2,5,10,23,505,23,495)
# t1 = sorted(t)
# print(t1) 
# print(max(t))

# s1 = "Kanishak"
# print(s1)

# # d = dict(s1)
# # print(d) 

# t = tuple(s1)
# print(t)

# t1 = set(s1)
# print(t1)

# t2 = list(s1)
# print(t2)

# # tuple unpacking

# t = (10,20,30)

# a,b,c = t
# print(a)
# print(b)
# print(c)

# # tuple packing

# a = 10
# b = 20
# c = 30

# t = a,b,c
# print(t)
# print(type(t))


# wap to count vowels to the given string from the user

# s = input("Enter a string: ")

# vowels = "aeiouAEIOU"
# vowel_count = 0

# for char in s:
#     if char in vowels:
#         vowel_count += 1

# print("Number of vowels in the string:", vowel_count)

# wap to count consonants to the given string from the user

# s = input("Enter a string: ")

# vowels = "aeiouAEIOU"
# consonant_count = 0

# for char in s:
#     if char not in vowels:
#         consonant_count += 1

# print("Number of consonants in the string:", consonant_count)

# d = {1: 'omi' , 3 : 4, 1: 'om', 5: 2.9, 1: 'omiraj', 1: 'ankit'}

# print(d)

# x = [1, 2, 3, 4, 5, 6]

# print(bytes(x))


# print("om" in d)

# wap to find even no. and odd no.

# n  = int(input("Enter a number: "))
# def even_odd(n):
#     if n % 2 == 0:
#         print(n, "is Even")
#     else:
#         print(n, "is Odd")

# even_odd(n)

# def add(a,b):
#     return a + b

# sum = add(10,20)
# print("Sum:", sum)

# def add(a, b):
#     print("this output:",a + b)
#     # return a + b

# result = add(10, 20)

# print("Result:", result) # if i don't use return then it will print None because function does not return any value


# a = 10

# def f1():
#     a = 99
#     print("access local variable:-",a)
#     print("Access global variable:-",globals()['a'])

# f1()

# def f1(name,msg):
#     print("Hello",name,msg)
    
# f1(name = "kanishak", msg = "Hi")
# f1(msg='hello', name="kannu")


# a = 10

# def f1():
#     global a
#     a = 30
#     print(a)

# def f2():
#     print(a)
    
# f2()
# f1()
# f2()

# def add(a,b):
#     print(a+b)
    
# add(10,20)
# # add(10)
# add(19,2,3)

# def f1(*n):
#     print(n)
    
# f1("sai","om")
# f1()
# f1(10,20,30)
# f1("saiket",10,"harsh")

# def add(*n):
#     print("sum is: ", n+n)
    
# add(1,2)

# n = int(input("enter a no:-"))
# def fact(n):
#     if n == 0:
#         return 1
#     else:
#         result = n*fact(n-1)
#     return result

# print("factorial of",n,"is", fact(n))
# print("----------------Greet Function--------------------")
# def greet(n):
#     if n == 0:      
#         return 1

#     print("hello")
#     return greet(n - 1)   

# print(greet(n))

# def f1():
#     print("hello")

# def outer():
#     print("I am outer function")

#     def inner():
#         print("I am inner function")

#     inner()

# outer()

# from array import array

# a = array('i', [])

# n = int(input("Enter your length of array: "))

# for i in range(n):
#     a.append(i)

# print(a)

# import numpy as np

# a = np.array([[1, 2, 3, 4, 5, 6],[1, 2, 3, 4, 5]] , dtype=object)
# print(a)
# print(type(a))
# s = a.shape
# print(s)
# print(type(s))

# b = np.array([[1, 2, 3, 4, 5, 6],[1, 2, 3, 4, 5, 6]])
# print(b)
# print(type(b))
# c = b.shape
# print(c)
# print(type(c))

# print(b)
# print(type(b))
# print(b.size)
# print(b[4])
# print(b.ndim)
# print(b.dtype)

# from numpy import *
# a = ones(8,int)
# print(a)

# strs = ["flower","flow","flight"]
# print(strs[:1])



# import numpy as np

# print(np.__version__)


# for i in range(1, 11):
#     if i == 5:
#         break
#     print(i)

# class Student:
#     def __init__(self, m1, m2, m3):
#         self.m1 = m1
#         self.m2 = m2
#         self.m3 = m3
    
#     def avg(self):
#         return (self.m1 + self.m2 + self.m3) / 3
    
# s1 = Student(78, 89, 76)
# s2 = Student(78, 69, 97)

# print("Average marks of student 1:", s1.avg())
# print("Average marks of student 2:", s2.avg())

# Class method is a method that is bound to the class and not the instance of the class. It can access and modify class state that applies across all instances of the class. Class methods are defined using the @classmethod decorator and take cls as their first parameter, which refers to the class itself.
# class student:
    
#     inst = "Grass" # Static variable
    
#     def __init__(self, m1, m2, m3):
#         self.m1 = m1
#         self.m2 = m2
#         self.m3 = m3
        
#     def avg(self): # Instance method
#         print((self.m1 + self.m2 + self.m3) / 3)
    
#     @classmethod
#     def m4(cls):  # cls act as a self , we want to define a class method so we can use @classmethod decorator
#         print(cls.inst)
        
# s1 = student(78, 89, 76)
# s2 = student(78, 69, 97)

# s1.avg()
# s2.avg()

# student.m4() # we can call class method by using class name

# class Test:
#     a = 100
    
#     def __init__(self):
#         print("Inside the constructor")
#         print(self.a)
#         print(Test.a)
#         del Test.a
    
#     def m1(self):
#         print("Inside of the instance method")
#         print(self.a)

        
#     @classmethod
#     def m2(cls):
#         print("Inaide the class method")
#         print(cls.a)
#         print(Test.a)
        
#     @staticmethod
#     def m3():
#         print("Inside static method")
#         print(Test.a)
        
# t = Test()
# t.m1()
# t.m2()
# t.m3()

# print()

# print("outside of the class")
# print(t.a)
# print(Test.a)

# l1 = [1,2,3]
# l2 = [10, 20]

# res = {i+j for i in l2 for j in l1}
# print(res)

# class Student:
#     __slots__ = ("name","age")
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
        
# s1 = Student("om",21)
# s1.city = "goa"
# print(s1.name)
# print(s1.age)
# print(s1.city)

# class student:
#     def __init__(self,marks):
#         self.__marks = marks
        
#     @property
#     def marks(self):
#         return self.__marks
    
#     @marks.setter
#     def marks(self,value):
#         if value >= 0 and value <= 100:
#             self.__marks = value
            
#         else:
#             print("Invalid Marks")
# s1 = student(80)
# s1.marks = 960 # here if you don't use print then setter automatically print the result which doesn't meet the condition like s1.marks = 960 does not match condition if value >= 0 and value <= 100: self.__marks = value so it print invalid marks, if the condition matches then it will store the result in memory when we want to print the result it will print it.
# print(s1.marks)


# class student:
#     name = "Kannu"
    
#     def __init__(self, m1, m2, m3):
#         self.m1 = m1
#         self.m2 = m2
#         self.m3 = m3
        
#     def avg(self):
#         print((self.m1 + self.m2 + self.m3)/3)
        
#     @classmethod
#     def m4(cls):
#         print(cls.name)
        
# s1 = student(78, 89, 49)
# s2 = student(83, 92, 29)

# s1.avg()
# s2.avg()

# s1.m4()

# class Test:
#     a = 100
    
#     def  __init__(self):
#         print("Inside the constructor")
#         print(self.a)
#         print(Test.a)
        
#     def m1(self):
#         print("Inside the method")
#         print(self.a)
#         print(Test.a)
#     @classmethod
#     def m2(cls):
#         print("Inside the class method")
#         print(cls.a)
#         print(Test.a)
        
#     @staticmethod   
#     def m3():
#         print("Inside the static method")
#         print(Test.a)
        
# t = Test()
# t.m1()
# t.m2()
# t.m3()

# print("Outside of the class")
# print(t.a)
# print(Test.a)


# class car:
#     def __init__(self):
#         self.__updatesoftware()
        
#     def __updatesoftware(self):
#         print("car software updating...")
        
# c = car()
# c._car__updatesoftware()


# class Sound:
#     def animal(self):
#         print("Animal Sounds")
    
# class Dog(Sound):
#     def puppy(self):
#         print("Puppy sound pee pee..")
    
# class Cat(Sound):
#     def kiten(self):
#         print("Kiten sounds meow meow--")
        
# d = Dog()
# d.animal()
# d.puppy()

# print(isinstance(Sound,Dog))

# c = Cat()
# d.animal()
# c.kiten()


# nums = [1,2,3,45,6]

# print(max(nums))

# nums1 = [1, 2, 3, 4, 5]

# nums2 = [1, 2, 7]

# nums3 = nums1 + nums2
# nums3 = list(set(nums3))
# print(sorted(nums3), type(nums3))

try:
    print("try block")
except:
    print("except block")
finally:
    print("finally block")
