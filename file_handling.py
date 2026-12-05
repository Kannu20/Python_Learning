f = open("sample.txt", "w")

print("File name is: ",f.name)
print("File mode is: ",f.mode)
print("is file writable: ",f.writable())
print("is file readable: ",f.readable())
print("is file close: ",f.close)
f.close()
print("is file close",f.closed)
