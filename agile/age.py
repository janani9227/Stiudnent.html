age=int(input("Enter your age"))
a="Children" if 0<=age<19 else ""
b="Adult" if 18<age<41 else ""
c="Old" if age>40 else ""
print(a)
print(b)
print(c)