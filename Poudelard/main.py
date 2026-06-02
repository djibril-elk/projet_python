from chapitres.chapitre_1 import lancer_chapitre_1
from chapitres.chapitre_2 import lancer_chapitre_2
from chapitres.chapitre_3 import lancer_chapitre_3
from chapitres.chapitre_4 import lancer_chapitre_4
import time


joueur = lancer_chapitre_1() 

lancer_chapitre_2(joueur)
time.sleep(2)
lancer_chapitre_3(joueur)

lancer_chapitre_4(joueur)