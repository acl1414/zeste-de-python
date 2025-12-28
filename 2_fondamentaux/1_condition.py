#
# Les conditions
#
# Rem 
# - indentatoin sous le if
# - parenthèse facultative pour la condition

vitesse =100


# condition simple
if (vitesse > 100) :
    print("Tu roules trop vites")
    print("Ralenti !")


# condition avec else

if vitesse > 100 :
    print("Tu roules encore trop vites")
else :
    print("Tu roules bien")

# condition avec elif
if vitesse > 100 :
    print("Tu roules encore trop vites")
elif vitesse < 100 :
    print("Tu roules bien")
else:
    print("Tu roules à 100")


print("Fin du programme")
