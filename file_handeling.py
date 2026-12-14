f = open("demo.txt", "r+")
data = f.read()
print(data)
print(type(data))
print(len(data))
f.write("\nI AM CURRENTLY LEARNING PYTHON ")
f.close()  

a= open("sample.txt", "w")
a.close()

import os
os.remove("sample.txt")