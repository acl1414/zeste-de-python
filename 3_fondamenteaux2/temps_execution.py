#
# Python temps d'execution d'une fonction
#

def plus_petit_diviseur(n) :
    d=2

    while n%d != 0 :
        d=d+1
    return d

# mesure temps d'execution d'une fonction 
import timeit

nb=10000
temps = (timeit.timeit("plus_petit_diviseur(873)",
                       setup="from __main__ import plus_petit_diviseur",
                       number=nb))

print("Temps d execution en seconde pour " ,nb, " execution = ", temps, " s")

