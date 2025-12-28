#
# La fonction Random
#
# ==> randint(a,b)  ==> renvoie un entier entre a et b
# ==> random()      ==> renvoie un flottant entre 0 et 1
from random import *
from math import *

nbRandom = randint (1,10)
print("nombre aléatoire entre 1 et 10 = ",nbRandom)


x = random()
print ("nombre flottant au hasard=",x)

# nb aléatoire avec random
max=10

nb = floor(x * max) +1
print(nb)