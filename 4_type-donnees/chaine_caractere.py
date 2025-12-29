#
# Python :  Chaine de caractere
# ******************************
#
# - une chaine est délimitée par des guillemets simple ou double
# - la concatenation se fait par l opérateur +
# - la longueur de la chaine peut être recupére par la fonction len
# - On peut recupérer un caractère de la chaine via : nom_de_la_chaine[num_caractere] ==> 0 base
# - On peut recuperer une sous chaine via : nom_de_la_chaine[debut:fin]
# - ord("A") ==> permet de récupérer le code ascii d'un caractere
# - chr(65) ==> permet de récuperer la lettre correspondant au code ascii



chaine1 = "Bonjour"
chaine2 = 'le monde'
espace = " "

# Concaténation
phrase = chaine1 + espace + chaine2
print(phrase)

# longeur d'une chaine
nb = len(phrase)
print("longeur de la phrase : ", nb)


# Récupérer un carcatère d'une chaine
print("Premier caractère = ",phrase[0])
print("Dernier caractère = ",phrase[len(phrase)-1])

# Récupérer une sous chaine d'une chaine
print("7 premier caractère = ",phrase[0:7])

# parcourir tous les caractère d'une chaine
for carac in phrase :
    if (carac in ["a","e","i","o","u"]) : # verifier si un carctère fait partie d'une liste
        print (carac, " ==> voyelle")
    
    if (carac not in ["a","e","i","o","u"]) : # verifier si un carctère ne faitpas partie d'une liste
        print (carac, " ==> consonne")   


# Recupérer le code ascii d'un caractere
print("Le code ascii de 'A' est : ",ord("A"))

# Recupérer le code ascii d'un caractere
print("La lettre correspondant au code ascii de 65 est : ",chr(65))
