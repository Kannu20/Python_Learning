# import sys
# sys.path.append(r"E:\Python\pacakage_concept")

# from pacakage_concept import module__1
# from pacakage_concept import module__2

# module__1.display()
# module__2.show()


def mydiv(div):
    def inner(a,b):
        if a<b:
            a,b = b,a
        return div(a,b)
    return inner

def div(a,b):
    print(a/b)
    
d = mydiv(div)
d(2,4)
d(6,2)

# def f1():
#     print("hello")
    
# f1()

# def f1():
#     return "Hello"
# print(f1())

