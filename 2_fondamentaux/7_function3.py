#
# les fonctions avec 
# - plusieurs parametreset 
# - plusieurs valeurs return
#
    


def calcul_somme_produit(a, b):     # definition d'une fonction avec plusieurs parametre et valeurs de retour
    """ Calcul la somme et le produit de 2 nombre""" # Description (doc) de la fonction
    s = a + b
    p = a * b
    return s, p




x=3
y=2

somme, produit = calcul_somme_produit(x, y)       # Appel de la fonction et récupération des résultats

print("La somme de",x, " et ", y , " est :", somme)
print("Le produit de",x, " et ", y , " est :", produit)





