# f = open("sample.txt", "w")

# print("File name is: ",f.name)
# print("File mode is: ",f.mode)
# print("is file writable: ",f.writable())
# print("is file readable: ",f.readable())
# print("is file close: ",f.close)
# f.close()
# print("is file close",f.closed)

# f = open("abc.txt",'w')
# f.write("Hello\n")
# f.write("Good morning\n")
# print("Data written to the file")
# f.close()

# f = open("abc.txt",'a')
# f.write("My name is kanishak\n")
# print("Data written to the file")
# f.close()

# f = open("abdc.txt",'x')
# f.write("Hi\n")
# f.write("How are you\n")

# f = open("abc.txt",'r')
# data = f.read()
# print(data)
# f.close()

# f = open("abc.txt",'r')
# data = f.readline()
# print(data)
# f.close()

# f = open("abc.txt",'r')
# data = f.readlines()
# print(data)
# f.close()

# with open("main.txt","w") as f:
#     f.write("Hello\n")
#     f.write("How are you\n")

# data = "my name is kannu"
# f = open("demo4.txt","w")
# f.write(data)
# f.close()
# with open("demo4.txt","w+") as f:
#     print("current cursor position: ",f.tell())
#     txt = f.read()
#     print(txt)
#     print("Current cursor position", f.tell())
#     f.seek(11)
#     print("Current cursor position", f.tell())
#     f.write("vipul")
#     f.seek(0)
#     txt = f.read()
#     print("Data after modification")
#     print(txt)

# output 
# current cursor position:  0

# Current cursor position 0
# Current cursor position 11
# Data after modification
# vipul


# data = "my name is kannu"
# f = open("demo4.txt","w")
# f.write(data)
# f.close()
# with open("demo4.txt","r+") as f:
#     print("current cursor position: ",f.tell())
#     txt = f.read()
#     print(txt)
#     print("Current cursor position", f.tell())
#     f.seek(11)
#     print("Current cursor position", f.tell())
#     f.write("vipul")
#     f.seek(0)
#     txt = f.read()
#     print("Data after modification")
#     print(txt)

# output
# current cursor position:  0
# my name is kannu
# Current cursor position 16
# Current cursor position 11
# Data after modification
# my name is vipul

