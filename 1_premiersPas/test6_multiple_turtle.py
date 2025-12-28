#
# Test : turtle : Création de plusieurs tortues
#
from turtle import *

t1 = Turtle() # creation objet turtle1
t2 = Turtle() # creation objet turtle2

t1.color("red") 
t1.left(90)        
t1.width(5)   
t1.forward (100)   
t1.left(90)
t1.forward (100)

t2.color("blue") 
t2.left(270)        
t2.width(5)    
t2.forward (100)   
t2.left(90)
t2.forward (100)

posT2 =t2.position()            # on récupère la position de t2

angleT1 = t1.towards(posT2)     # on récupère l'angle (par rapport à l'horizontale) entre t1 et t2

t1.setheading(angleT1)          # on orient t1 en fonction de l'angle mis en paramètre
t1.color("green")
t1.forward(270)

exitonclick


