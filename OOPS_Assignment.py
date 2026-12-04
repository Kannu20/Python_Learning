
# Section A: Class, Object and Constructor
# Q1. Create a class Student with a constructor that takes name and age and stores them as instance variables. Create an object with name "Ravi" and age 20, then print the name and the age (on separate lines). [2 marks]
# Expected output: Ravi 
# 20

# class Student:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age

# student = Student("Ravi", 20)
# print(student.name)
# print(student.age)

# Q2. Create a class Car with a constructor that takes brand and color. Add a method show() that prints the details. Create the object Car("Toyota", "Red") and call show(). [2 marks] 
# Expected output: Brand: Toyota, Color: Red

# class Car:
#     def __init__(self, brand, color):
#         self.brand = brand
#         self.color = color
        
#     def show(self):
#         print(f"Brand: {self.brand}, Color: {self.color}")
        
# car = Car("Toyota", "Red")
# car.show()

# Q3. Create a class Person whose constructor takes name with the default value "Guest". Create one object without giving a name and another object with the name "Amit". Print the name of both objects. [2 marks]
# Expected output: Guest Amit

# class Person:
#     def __init__(self, name="Guest"):
#         self.name = name

# person1 = Person()
# person2 = Person("Amit")
# print(person1.name)
# print(person2.name)

# Q4. Create a class Rectangle with a constructor taking length and breadth, and a method area() that returns the area. Create a rectangle with length 5 and breadth 3 and print its area. [2 marks]
# Expected output: 15

# class Rectangle:
#     def __init__(self, length, breadth):
#         self.length = length
#         self.breadth = breadth
        
#     def area(self):
#         return self.length * self.breadth

# rectangle = Rectangle(5, 3)
# print(rectangle.area())

# Q5. Create a class Book whose constructor prints "Book object created". Create two objects of this class. [2 marks]
# Expected output: Book object created 
# Book object created

# class Book:
#     def __init__(self):
#         print("Book object created")
        
# book1 = Book()
# book2 = Book()

# Section B: Types of Variables (Instance, Static, Local)
# Q6. Instance variable: Create a class Dog with an instance variable name set through the constructor. Create two dogs named "Tommy" and "Bruno" and print the name of each. [2 marks] 
# Expected output: Tommy Bruno

# class Dog:
#     def __init__(self, name):
#         self.name = name

# dog1 = Dog("Tommy")
# dog2 = Dog("Bruno")
# print(dog1.name)
# print(dog2.name)

# Q7. Static (class) variable: Create a class Student with a static variable school = "ABC School". Create an object, then print the school using the class name and again using the object. [2 marks] 
# Expected output: ABC School 
# ABC School

# class Student:
#     school = "ABC School"
    
#     def __init__(self, name):
#         self.name = name
        
# student = Student("Kanishak")

# print(Student.school)
# print(student.school)

# Q8. Local variable: Create a class Calculator with a method add_numbers() that has two local variables a = 10 and b = 20 and returns their sum. Print the result of calling the method. [2 marks]
# Expected output: 30

# def add_numbers():
#     a = 10
#     b = 20
#     return a + b

# print(add_numbers())

# Section C: Types of Methods (Instance, Class, Static)
# Q9. Instance method: Create a class Circle with a constructor taking radius and an instance method area() that returns 3.14 * radius * radius. Print the area of a circle with radius 2. [2 marks]
# Expected output: 12.56

# class Circle:
#     def __init__(self, radius):
#         self.radius = radius
        
#     def area(self):
#         return 3.14 * self.radius * self.radius
    
# c = Circle(2)
# print(c.area())

# Q10. Class method: Create a class Counter with a static variable count = 0 and a class method increase() that adds 1 to count. Call increase() two times using the class name and print count. [2 marks]
# Expected output: 2

# class Counter:
#     count = 0
    
#     @classmethod
#     def increase(cls):
#         cls.count += 1
#         return cls.count
# c = Counter()
# c.increase()
# c.increase()
# print(c.count)

# Q11. Static method: Create a class MathOps with a static method add(a, b) that returns the sum. Call it without creating an object and print add(5, 7). [2 marks]
# Expected output: 12

# class MathOps:
#     @staticmethod
#     def add(a, b):
#         return a + b
    
# print(MathOps.add(5, 7))

# Section D: Encapsulation 
# Q12. Create a class BankAccount with a private variable __balance (set through the constructor), a method deposit(amount) and a method get_balance(). Create an account with 1000, deposit 500 and print the balance. [2 marks] 
# Expected output: 1500

# class BankAccount:
#     def __init__(self, balance):
#         self.__balance = balance
        
#     def deposit(self, amount):
#         self.__balance += amount
        
#     def get_balance(self):
#         return self.__balance
    
# account = BankAccount(1000)
# account.deposit(500)
# print(account.get_balance())


# Q13. Create a class Employee with a private variable __salary = 20000 and a method get_salary(). Print the salary using get_salary(). Then, inside a try-except block, try to print emp.__salary directly and, if an AttributeError occurs, print "Cannot access private variable". [2 marks] 
# Expected output: 20000 Cannot access private variable

# class Employee:
#     def __init__(self):
#         self.__salary = 20000
        
#     def get_salary(self):
#         return self.__salary
    
# emp = Employee()
# print(emp.get_salary())

# try:
#     print(emp.__salary)
# except AttributeError:
#     print("Cannot access private variable")

# Section E: Abstraction (Abstract Class and Abstract Method)
# Q14. Create an abstract class Shape with an abstract method area(). Create a class Square that inherits from Shape and implements area() using a side length given in the constructor. Print the area of a square with side 4. [2 marks] 
# Expected output: 16

# from abc import *

# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass
    
# class Square(Shape):
#     def __init__(self, side):
#         self.side = side
        
#     def area(self):
#         return self.side * self.side
    
# square = Square(4)
# print(square.area())

# Q15. Create an abstract class Vehicle with an abstract method start(). Create two child classes Car (start prints "Car started") and Bike (start prints "Bike started"). Create one object of each and call start(). [2 marks]
# Expected output: Car started Bike started

# from abc import ABC, abstractmethod

# class Vechicle(ABC):
#     @abstractmethod
#     def start(self):
#         pass
    
# class Car(Vechicle):
#     def start(self):
#         print("Car started")
    
# class Bike(Vechicle):
#     def start(self):
#         print("Bike started")
        
# c = Car()
# b = Bike()
# c.start()
# b.start()


# Q16. Create an abstract class Animal with an abstract method sound(). Inside a try-except block, try to create an object of Animal directly. If a TypeError occurs, print "Cannot create object of abstract class". [2 marks] 
# Expected output: Cannot create object of abstract class

# from abc import *

# class Animal(ABC):
#     @abstractmethod
#     def sound(self):
#         pass

# try:
#     a = Animal()
# except TypeError:
#     print("Cannot create object of abstract class")


# Section F: Polymorphism (Overriding and Overloading) 
# Q17. Method overriding: Create a class Animal with a method speak() that prints "Animal makes a sound". Create a class Dog that inherits Animal and overrides speak() to print "Dog barks". Create a Dog object and call speak(). [2 marks] 
# Expected output: Dog barks

# class Animal:
#     def speak(self):
#         print("Animal makes a sound")
        
# class Dog(Animal):
#     def speak(self):
#         print("Dog barks")
        
# d = Dog()
# d.speak()

# Q18. Method overloading: Create a class Calculator with one method add(a, b, c=0) that returns the sum, so it works with both 2 and 3 numbers. Print add(2, 3) and add(2, 3, 4). [2 marks] 
# Expected output: 5 9

# class Calculator:
#     def add(self, a, b, c=0):
#         return a + b + c
    
# c = Calculator()
# print(c.add(2, 3))
# print(c.add(2, 3, 4))

# Q19. Polymorphism: Create two classes Cat and Dog, each with a method sound() that prints "Meow" and "Bark" respectively. Put one object of each in a list and use a for loop to call sound() on every object. [2 marks] 
# Expected output: Meow 
# Bark

# class Cat:
#     def sound(self):
#         print("Meow")
        
# class Dog:
#     def sound(self):
#         print("Bark")
        
# c = Cat()
# d = Dog()

# a = [c, d]

# for animal in a:
#     animal.sound()
    
    
# Section G: Inheritance (Single, Multilevel, Multiple, Hierarchical, Hybrid) Q20. Single inheritance: Create a class Person with a method greet() that prints "Hello, I am a person". Create a class Student that inherits Person and has a method study() that prints "I am studying". Create a Student object and call both methods. [2 marks] 
# Expected output: Hello, I am a person I am studying

# class Person:
#     def greet(self):
#         print("Hello, I am a person")
        
# class Student(Person):
#     def study(self):
#         print("I am studying")
        
# s = Student()
# s.greet()
# s.study()

# Q21. Multilevel inheritance: Create Grandfather (method house() prints "Grandfather has a house"), Father inheriting Grandfather (method car() prints "Father has a car") and Son inheriting Father (method bike() prints "Son has a bike"). Create a Son object and call all three methods. [2 marks]
# Expected output: Grandfather has a house Father has a car Son has a bike

# class Grandfather:
#     def house(self):
#         print("Grandfather has a house")
        
# class Father(Grandfather):
#     def car(self):
#         print("Father has a car")
        
# class Son(Father):
#     def bike(self):
#         print("Son has a bike")
        
# s = Son()
# s.house()
# s.car()
# s.bike()

# Q22. Multiple inheritance: Create Father (method skill1() prints "Father: Driving") and Mother (method skill2() prints "Mother: Cooking"). Create a class Child that inherits both. Create a Child object and call both methods. [2 marks]
# Expected output: Father: Driving
# Mother: Cooking

# class Father:
#     def skill1(self):
#         print("Father: Driving")
        
# class Mother:
#     def skill2(self):
#         print("Mother: Cooking")
        
# class child(Father, Mother):
#     pass

# c = child()
# c.skill1()
# c.skill2()


# Q23. Hierarchical inheritance: Create a parent class Animal with method eat() that prints "Eating food". Create two child classes Dog (method bark() prints "Dog barks") and Cat (method meow() prints "Cat meows"). Create one object of each child and call eat() and its own method. [2 marks] 
# Expected output: Eating food Dog barks Eating food Cat meows

# class Animal:
#     def eat(self):
#         print("Eating food")
        
# class Dog(Animal):
#     def bark(self):
#         print("Dog barks")
        
# class Cat(Animal):
#     def meow(self):
#         print("Cat meows")
        
# d = Dog()
# d.eat()
# d.bark()

# c = Cat()
# c.eat()
# c.meow()

# Q24. Hybrid inheritance: Create class A (method show_a() prints "Class A"), B and C both inheriting A (show_b() prints "Class B", show_c() prints "Class C"), and class D inheriting both B and C (show_d() prints "Class D"). Create a D object and call all four methods. [2 marks] 
# Expected output: Class A Class B Class C Class D

# class A:
#     def show_a(self):
#         print("Class A")
        
# class B(A):
#     def show_b(self):
#         print("Class B")
    
# class C(A):
#     def show_c(self):
#         print("Class C")
        
# class D(B, C):
#     def show_d(self):
#         print("Class D")
        
# d = D()
# d.show_a()
# d.show_b()
# d.show_c()
# d.show_d()

# Q25. Constructor in inheritance: Create a parent class Person with a constructor taking name. Create a child class Student whose constructor takes name and marks and uses super() to call the parent constructor. Create Student("Riya", 85) and print the name and the marks. [2 marks] 
# Expected output: Riya 85

# class Person:
#     def __init__(self, name):
#         self.name = name
        
# class Student(Person):
#     def __init__(self, name, marks):
#         super().__init__(name)
#         self.marks = marks
        
# s = Student("Riya", 85)
# print(s.name)
# print(s.marks)