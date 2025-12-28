#
# Python : les listes
#
# _ Attention les éléments d'une liste sont 0 base
# - liste.append(element) ==> ajoute un élément à une liste
# - len(liste) ==> renvoie le nombre d'element à une liste
#

#Définition d'une liste d'entier
liste1 = [1,2,3,4,5]

#Définition d'une liste de string
liste2 = ["tintin","milou","Hadock"]

#Définition d'une liste vide
liste3 = [] 

# affichage d'un élément d'une liste
print(liste2[1]) # affiche milou (le deuxième élément de la liste)

# ajout d'un élément
liste2.append("Dupond")

# récupérer le nombre d'element d'une liste
print(len(liste2))

# Parcours des éléments d'une liste ==> facon 1
for element in liste2:
    print (element)

n = len(liste2)
for i in range (n) :
    print("element ",i, " ==> ",liste2[i])    