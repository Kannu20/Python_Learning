def square(n):
    return n**n

print("Square of 3 is 9")
print("Square of 4 is 16")
print("Square of 5 is 25")

print(square(3))
print(square(4))
print(square(5))

# with using assertion
def square(n):
    return n**n

assert square(3) == 9 , "Square of 3 is 9"
assert square(4) == 16 , "Square of 4 is 16"
assert square(5) == 25 , "Square of 5 is 25"

print(square(3))
print(square(4))
print(square(5))