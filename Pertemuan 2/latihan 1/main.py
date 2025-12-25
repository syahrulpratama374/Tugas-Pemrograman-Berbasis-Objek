import module

print(module.counter)
print(module.__counter1)


from module import jumlahkan, kalikan

mylist=[1, 2, 3, 4, 5]

print(jumlahkan(mylist))
print(kalikan(mylist))