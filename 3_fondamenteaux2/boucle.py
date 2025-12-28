#
# Python : Boucle tant que
#

print("Test d'une boucle de 10 execution")
n = 10

while (n >= 0) :  # Boucle qui s'execute tant que n >=0
    print(n)
    n = n- 1

# Recherch e des puissance de 2 < 100
print("Puissance de 2 < 1000")
n=1
p = 2**n
while (p <= 1000) :
    print("2 **",n , " = ",p)
    n=n+1
    p = 2**n


def plus_petit_diviseur(n) :
    d=2

    while n%d != 0 :
        d=d+1
    return d


n=91
print ("Plus petit diviseur de ",n," = ",plus_petit_diviseur(91))
    