import zipfile

f = zipfile.ZipFile("file.zip", "w", zipfile.ZIP_DEFLATED)

f.write("abc.txt")
f.write("abdc.txt")
f.write("demo.txt")
f.write("demo2.txt")

print("ZIP files is created")

f.close()

from zipfile import *

f = ZipFile("file.zip", "r", ZIP_STORED)

names = f.namelist()

print(names)

f.close()