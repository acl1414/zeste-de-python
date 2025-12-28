#
# input au clavier
#
# Attention : input renvoie toujours une chaine de caractère


prenom = input("Quel est ton nom ?")

print("Bonjour", prenom)

ageAsChaine = input("Quel est ton age ?")
age = int(ageAsChaine)

if (age >= 18) :
    print ("Tu es majeur")
else :
    print ("tu es mineure")

print("Ton age est :", age)