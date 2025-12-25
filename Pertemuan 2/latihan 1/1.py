
import math
import sys


import math, sys


math.pi
print(math.pi)


print(math.sin(math.pi/2))


print(math.e)

#=================================
def sin(x):
      if 2 * x == pi:
            return 0.99999999
      else:
            return None
      
pi = 3.14
print (sin(pi/2))


#================================
from math import sin, pi
print(sin(pi/2))

#================================
from math import e
print(e)


#================================
from math import *
print(sin(pi/2))
print(e)


#===============================
import math as m
print(m.sin(m.pi/2))
#===============================
from math import sin as sine, pi as PI
print(sine(PI/2))


#===============================
import math
print(dir(math))
#===============================
import sys
print(dir(sys))
#===============================
from math import e, exp, log

print(pow(e, 1)== exp(log(e)))
print(pow(2, 2)== exp(2 * log(2)))
print(log(e, e)== exp(0))

from math import ceil, floor, trunc

x = 1.4
y = 2.6

print(floor(x), floor(y))
print(floor(-x), floor(-y))
print(ceil(x), ceil(y))
print(ceil(-x), ceil(-y))
print(trunc(x), trunc(y))
print(trunc(-x), trunc(-y))


#==============================
from random import random

for i in range(1):
      print (random())

#==============================
from random import random, seed

seed(5)
for i in range (1):
      print(random())

#=============================
from random import randrange, randint

print(randrange(1), end='')
print(randrange(0, 1), end='')
print(randrange(0, 1, 1), end='')
print(randint(0, 1))
for i in range (10):
      print(randint(1, 10), end=',')

#=============================
from random import choice, sample

my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print()
print(choice(my_list))
print(sample(my_list, 5))
print(sample(my_list, 10))