bilangan1 = 1
bilangan2 = 0
print(bilangan1/bilangan2)
print("<< End Program >>")


my_list = []
idx = 0
print(my_list[idx])
print("<< End Program >>")


bilangan1 = 1
bilangan2 = 0

if bilangan2 != 0:
    print(bilangan1/bilangan2)
else:
    print("Operasi matematika tidak dapat dijalankan")
print("<< End Program >>")


my_list = []
idx = 0

if (idx>-1 & idx<len(my_list)):
    print(my_list[idx])
else:
    print("Operasi tidak dapat dijalankan")
print("<< End Program >>")


bilangan1 = 1
bilangan2 = 0

try:
    print(bilangan1/bilangan2)
except:
    print("Operasi matematika tidak dapat dijalankan")
print("<< End Program >>")


my_list = [9]
idx = 0

try:
    print(my_list[idx])
except:
    print("Operasi tidak dapat dijalankan")
print("<< End Program >>")


def print_exception_tree(thisclass, nest = 0):
    if nest > 1:
        print("   |" * (nest - 1), end="")
    if nest > 0:
        print("   +---", end= "")

    print(thisclass.__name__)

    for subclass in thisclass.__subclasses__():
        print_exception_tree(subclass, nest + 1)

print_exception_tree(BaseException)