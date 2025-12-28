#
# les fonctions avec parametres
#

def afficher_mois(numero):     # definition d'une fonction avec parametre :
    
    if numero==1:
        print("Nous sommes au mois de janvier")
    elif numero == 2 :   
        print("Nous sommes au mois de février")
    elif numero == 3 :   
        print("Nous sommes au mois de mars")
    elif numero == 4 :   
        print("Nous sommes au mois de avril")
    elif numero == 5 :   
        print("Nous sommes au mois de mai")
    
    return        


def calcul_cube(x):     # definition d'une fonction avec parametre et valeur de retour
    cube = x * x * x
    return cube






afficher_mois(2)         # Appel de la fonction

nb=2
cube = calcul_cube(nb)
print("Le cube de ",nb, " = ", cube)





