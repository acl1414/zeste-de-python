# 
# Python : Division euclidienne
# - calcul du quotient entier, du reste
#
a=100
b = 7


quotient = a // b   # renvoi un entier
quotientD = a / b    # renvoi un  décimal
reste = a % b       # renvoi du reste
print("Pour a = ",a)
print("et pour b = ",b)
print ("Le quotient est : ", quotient )
print ("Le reste est : ", reste )
print ("Le quotient décimal est : ", quotientD )


def chiffre_unite(a) :
    """Renvoie le chiffre des unité d'un nombre ==> soit le reste de sa division par 10"""
    result = a %  10 
    return result

def chiffre_dizaine(a) :
    """Renvoie le chiffre des dizaine d'un nombre ==> soit le reste de la division de ce nombre (divisé par 10) par 10 """
    q = a // 10
    result = q % 10
    return result





