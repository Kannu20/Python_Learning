# Section A: String Methods

# 1 Take s = "python programming". Use upper(), lower(), title(), capitalize() and swapcase() and print the result of each.

# s = "python programming"

# print(s.upper())
# print(s.lower())
# print(s.title())
# print(s.capitalize())
# print(s.swapcase())

# 2 For s = "Programming", print the length using len(), the first character, the last character, s[0:4], s[-3:] and s[::2].

# s = "Programming"
 
# print(len(s))
# print(s[0])
# print(s[-1])
# print(s[0:4])
# print(s[-3:])
# print(s[::2])


# 3 Reverse the string "Python" using slicing and print it.

# s = "Python"

# print(s[::-1])

# 4 Use strip(), lstrip() and rstrip() on the string " hello ". Print the length before and after using len().

# s =  " hello "
# print(len(s))
# print(s.strip())

# print(s.lstrip())

# print(s.rstrip())


# 5 Use replace() to change every "a" to "@" in "banana". Then replace only the first 2 occurrences using the count argument.

# s = "banana"

# print(s.replace("a","@"))

# print(s.replace("a","@",2))

# Use split() on "apple,banana,mango" with a comma. Then split the sentence "I love Python programming" by spaces and count the number of words.

# s = "apple,banana,mango"

# print(s.split(","))

# s = "I love Python programming" 
# print(s.split(" "))
# print(len(s.split(" ")))

# 7 Use join() to join the list ["Python", "is", "easy"] with a space, and then with a hyphen.

# l = ["Python", "is", "easy"]


# print(" ".join(l))
# print("-".join(l))


# 8 Use find() and index() to search for "o" in "hello world". What do both return when the character is not present? Also use rfind() to get the last position of "o".

# s = "hello world"

# print(s.find("f"))
# print(s.index("f"))

# if the character is not present then find will return -1 and index will give ValueError: substring not found

# 9 Use count() to count the letter "a" and the substring "an" in "banana".

# s = "banana"

# print(s.count("a"))
# print(s.count("an"))

# 10 Use startswith() and endswith() to check if the filename "report.pdf" ends with ".pdf" and starts with "rep".

# name = "report.pdf"

# print(name.startswith("rep"))
# print(name.endswith(".pdf"))

# 11 Use isalpha(), isdigit(), isalnum() and isspace() on these strings and print the results: a = "Python" b = "12345" c = "Python3" d = "   "

# a = "Python"
# b = "12345"
# c = "Python3" 
# d = "   "

# print(a.isalpha())
# print(b.isdigit())
# print(c.isalnum())
# print(d.isspace())

# 12 Use isupper() and islower() on "HELLO", "hello" and "Hello".



# s = "HELLO"
# s = "hello"
# s = "Hello"

# print(s.isupper())
# print(s.islower())


# 13 Use center() to place "Hi" in the middle of width 10 using "*". Use zfill() to make "42" a 5 digit number like 00042.
# s = "Hi"
# print(s.center(10,"*"))

# s = "42"
# print(s.zfill(5))

# Use partition() on "name=Riya" with "=" and print the three parts. Use splitlines() on a string that has two lines.

# s = "name=Riya"

# print(s.partition("="))
# s = "Hello Kanishak\nGood morning"
# print(s.splitlines())



# 15 Print My name is Riya and I am 20 years old using format() and then using an f-string, with the variables name and age.

# name = "Riya"
# age = 22
# print(f"My name is {name} and I am {age} year old".format(name,age))

# 16 Try to change the first letter of s = "hello" using s[0] = "J". Write the error and explain why strings are immutable. Then show the correct way to get "Jello".

# s = "hello"


# s[0] = "J"

# print(s)
# String is immuatable so this will give TypeError: 'str' object does not support item assignment
# print(s.replace(s[0], "J"))

# Section B: String Coding Practice (Interview Questions)

# 17 Write a program to check whether a string is a palindrome (for example madam, level).

# s = "madam"

# if s[:] == s[::-1]:
#     print("s is palindrome")
    
# else:
#     print("not palindrome")

# 18 Count the number of vowels and consonants in a string entered by the user.
# s = input("Enter string = ")

# vowel_count = 0
# consonant_count = 0

# for ch in s:
#     if ch.lower() in "aeiou":
#         vowel_count += 1
        
#     else:
#         consonant_count += 1
      
        
# print("Vowel count is = ", vowel_count)
# print("Consonants count is = ", consonant_count)

# 19 Check whether two strings are anagrams of each other (for example listen and silent).

# s = input("Enter string = ")
# s1 = input("Enter string1 = ")

# l = list(s)
# l.sort()

# l1 = list(s1)
# l1.sort()

# if l == l1:
#     print("s1 and s is anargam")
# else:
#     print("not anargam")

# 20 Reverse each word of a sentence but keep the word order the same. Example: hello world becomes olleh dlrow.

# s = "hello world"

# res = " ".join(word[::-1] for word in s.split())
# print(res)


# 21 Count the number of uppercase letters, lowercase letters, digits and spaces in a string.

# s = input("Enter s = ")

# count_uppercase = 0
# count_lowercase = 0
# count_digit = 0
# count_space = 0

# for ch in s:
#     if ch.isupper():
#         count_uppercase += 1
#     elif ch.islower():
#         count_lowercase += 1
#     elif ch.isdigit():
#         count_digit += 1
#     elif ch.isspace():
#         count_space += 1
        
# print("Uppercase = ",count_uppercase)
# print("lowercase = ",count_lowercase)
# print("digit = ",count_digit)
# print("space = ",count_space)


# Section C: List Methods

# 22 Create a list fruits = ["apple", "banana", "mango"]. Use append() to add "orange" at the end and print the list.

fruits = ["apple", "banana", "mango"]

# fruits.append("orange")
# print(fruits)

# 23 Use insert() to add "grapes" at index 1 in the list fruits. Print the list.

# fruits.insert(1, "grapes")
# print(fruits)

# 24 Given a = [1, 2, 3] and b = [4, 5, 6], use extend() to add all elements of b into a. What is the difference between append() and extend()? Show with an example

# a = [1,2,3]
# b = [4,5,6]
# a.extend(b)
# print(a)

# append() only add single value at the last position but extend() can add multiple elements at the last positon

# 25 Use remove() to delete the value 30 from nums = [10, 20, 30, 40]. What happens if you try to remove a value that is not in the list?

# nums = [10, 20, 30, 40]

# nums.remove(30)
# print(nums)

# nums.remove(302) # here if we want to remove a no. that are notpresent in the list that it will give value error list.remove(x): x not in list

# 26 Use pop() in two ways: without an index and with an index. Print the removed element each time. nums = [5, 10, 15, 20, 25]

# nums = [5, 10, 15, 20, 25]

# a = nums.pop()

# print("remove element is: ",a)
# print("pop without index: ",nums) 
# b = nums.pop(2)
# print("remove element is: ", b)
# print("pop with index: ", nums)
# 27 Use index() to find the position of "banana" in a list. Then use count() to count how many times 2 appears in [1, 2, 2, 3, 2].

# fruits = ["apple", "banana", "mango"]


# print(fruits.index("banana"))

# nums = [1, 2, 2, 3, 2]

# print(nums.count(2))

# 28 Sort the list [45, 12, 78, 3, 56] in ascending order using sort(), then in descending order using sort(reverse=True).

# list = [45, 12, 78, 3, 56]

# list.sort(reverse=True)

# print(list)

# Use reverse() to reverse a list. Also write one line to find the difference between sort() and sorted().

# list = [45, 12, 78, 3, 56] 

# list.reverse()
# print(list)

# print(list.sort())
# print(sorted(list))

# In python sort() will return none and sorted will sort the list in ascending order

# 30 Use copy() to make a copy of a list. Change the copy and show that the original list is not changed. Then show what happens when you use b = a instead.

# a = [45, 12, 78, 3, 56] 

# b = a.copy()

# b.append(12)
# print("original = ",a)
# print("copy = ",b)

# 31 Use clear() to empty a list and print it. Predict the output of the code below and explain it: x = [1, 2, 3] print(x.append(4)) print(x)

# x = [1, 2, 3]
# print(x.append(4)) 
# print(x)
# print(x.clear())
# print(x)

# Section D: Tuple Methods and Operations

# 32 Create a tuple t = (10, 20, 30, 20, 40, 20). Use count() to find how many times 20 appears.

# t = (10, 20, 30, 20, 40, 20)

# print(t.count(20))

# 33 Use index() to find the position of 30 in the tuple above. What error comes if the value is not present?

# t = (10, 20, 30, 20, 40, 20)
# print(t.index(30))
# print(t.index(50)) # if value is not present it will give value error that tuple.index(x): x not in tuple


# 34 Try to change the first element of a tuple. Write the error you get and explain why tuples are called immutable.

# t = (10, 20, 30, 20, 40, 20)

# we can't change in tuple because tuple is immutable and there is no method in tuple which can change the element


# 35 Use len(), min(), max() and sum() on the tuple (4, 9, 1, 7, 3).

# t = (4, 9, 1, 7, 3)

# print(min(t))
# print(max(t))
# print(sum(t))
# print(len(t))

# 36 Do tuple unpacking: assign student = ("Riya", 20, "BCA") to three variables name, age, course and print them.

# student = ("Riya", 20, "BCA") 

# name , age, course = student

# print(name)
# print(age)
# print(course)

# 37 A tuple cannot be changed. Show how to add an element to a tuple by converting it to a list, using append(), and converting it back to a tuple.

# t = (10, 20, 30, 20, 40, 20)

# l = list(t)
# print(l)

# l.append(50)
# print(l)

# t = tuple(l)
# print(t)

# Join two tuples (1, 2, 3) and (4, 5) using +. Repeat the tuple ("Hi",) three times using *. What is the type of (5) and (5,)?

# t1 = (1, 2, 3)
# t2 = (4, 5)

# print(t1 + t2)

# t3 = ("Hi",)
# print(t3*3)

# type of (5) is int and (5,) is tuple

# Section E: Set Methods

# Remove duplicates from the list [1, 2, 2, 3, 4, 4, 5] using a set. Print the result.

# l = [1, 2, 2, 3, 4, 4, 5]

# s = set(l)
# print(s)

# 40 Create an empty set s. Use add() to add 10, 20 and 30. What happens if you add 20 again?

s = set()

s.add(10)
s.add(20)
s.add(30)
# print(s)

s.add(20)
# print(s) # set does not accept duplicate element so if we try to add 20 again than nothing will happen because 20 is already added in set

# 41 Use update() to add multiple elements [40, 50, 60] into a set. Print the set.

# s.update([40, 50, 60])
# print(s)

# 42 Use remove() and discard() to delete an element that is not present in the set. Which one gives an error?

# s.remove(100)
# s.discard(10)
# print(s)

# remove will give key error

# 43 Use pop() on a set and print the removed element. Why can we not say which element will be removed? Then use clear() to empty the set.

# t = s.pop()
# print(s)
# print("remove element is: ",t)

# pop  will only remove the element which is on the 1st index / position

# s.clear()
# print(s)

# 44 For A = {1, 2, 3, 4} and B = {3, 4, 5, 6}, find the union() and intersection(). Also show the same using the operators | and &.

A = {1, 2, 3, 4}

B = {3, 4, 5, 6}

# print(A.union(B))
# print(A.intersection(B))

# print(A | B)
# print(A & B)

# 45 For the same sets A and B, find difference() (A - B and B - A) and symmetric_difference().

# print(A-B)
# print(B-A)

# print(A^B)

# x = {1, 2}
# y = {1, 2, 3, 4} 
# z = {8, 9}

# print(x.issubset(y))
# print(y.issuperset(x))

# print(z.isdisjoint(x))

# Section F: Dictionary Methods

# 47 Create a dictionary student = {"name": "Amit", "age": 20, "course": "BCA"}. Print the value of "name" using square brackets and using get().

student = {"name": "Amit", "age": 20, "course": "BCA"}

# print(student["name"])
# print(student.get("name"))

# 48 What is the difference between student["city"] and student.get("city")? Also use get("city", "Not Found") with a default value.

# print(student["city"])
# print(student.get("city"))

# the diff b/w student["city"] and student.get("city") is that in normal method when we call the key then it will give key error and when we use get then it will give none

# 49 Use keys(), values() and items() on the dictionary and print the result of each.

# print(student.keys())
# print(student.values())
# print(student.items())

# 50 Loop through a dictionary using items() and print each key and value in the format key : value.

# for k, v in student.items():
#     print(k, "=", v)

# 51 Use update() to add a new key "city": "Jaipur" and to change the age to 21 in the same dictionary.

# student["city"] = "Jaipur"
# print(student)

# 52 Use pop() to remove the key "course" and print the removed value. Use popitem() to remove the last inserted item. Also remove a key using the del keyword.

# s = student.pop("course")
# print("removed value is:",s)

# print(student)

# s = student.popitem()
# print(s)
# print(student)

# del student["name"]
# print(student)

# 53 Use setdefault() to add the key "country" with value "India" only if it is not present. What does it return if the key already exists?


# student.setdefault("country","india")
# student.setdefault("age")
# print(student)

# if the key is already exists then there will be no change

# 54 Create a dictionary from the list ["a", "b", "c"] with the value 0 for every key using fromkeys().

# d = ["a", "b", "c"]

# res = dict.fromkeys(d, 0)

# print(res)

# 55 Use copy() to copy a dictionary and clear() to empty the original. Check that the copy is still safe.

# student = {"name": "Amit", "age": 20, "course": "BCA"}

# new = student.copy()

# student.clear()

# print("Original dictionary:", student)
# print("Copied dictionary:", new)

# Section G: Mixed Practice (Bonus)

# 56 Write a program that takes a list of numbers, removes duplicates using a set, sorts the result, and prints it.

# nums = [1, 3, 3, 3, 5, 4, 5, 2]

# unique = set(nums)
# sorted = sorted(unique)

# print(sorted)

# 57 Count how many times each character appears in the string "programming" using a dictionary and the get() method

# s = "programming"

# chr_count = {}
# for char in s:
#     chr_count[char] = chr_count.get(char, 0) + 1
    
# print(chr_count)

# 58 Write a program to find the common elements and the unique elements between two lists using set methods.

# l1 = [1, 2, 3, 4, 5]
# l2 = [4, 5, 6, 7, 8]

# set1 = set(l1)
# set2 = set(l2)

# common_elements = set1 & set2 # or set1.intersection(set2)
# unique_elements = set1.symmetric_difference(set2) # or set1 ^ set2

# print("Common elements:", common_elements)
# print("Unique elements:", unique_elements)

# 59 Given two lists keys = ["name", "age", "city"] and values = ["Riya", 21, "Delhi"], create a dictionary from them.

# keys = ["name", "age", "city"]
# values = ["Riya", 21, "Delhi"]

# dict = dict(zip(keys, values))
# print(dict)

# 60 Complete the table: write which of str, list, tuple, set, dict is ordered, mutable, and allows duplicate elements. Give one example of each.
# -----------------------------------------------
# | Type | Ordered | Mutable | Allows Duplicates|
# |------|---------|---------|------------------|
# | str  | Yes     | No      | Yes              |
# | list | Yes     | Yes     | Yes              |
# | tuple| Yes     | No      | Yes              |
# | set  | No      | Yes     | No               |
# | dict | Yes     | Yes     | No               |
# -----------------------------------------------