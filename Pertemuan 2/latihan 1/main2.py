import extra.Iota

print(extra.Iota.FunctionI())

#print(extra.good.FunctionA())


import extra.Iota
import extra.good.alpha

print(extra.good.alpha.FunctionA())


import extra.good.best.sigma

print(extra.good.best.sigma.FunctionS())


import extra.ugly

#print(extra.ugly.omega.FunctionO())



import extra.ugly.omega

print(extra.ugly.omega.FunctionO())

from extra.ugly.omega import FunctionO

print(FunctionO())


from extra.ugly.omega import *
from extra.good.best.tau import *

print(FunctionO())
print(FunctionT())
