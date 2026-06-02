from univers.boutique import acheter_fournitures
from univers.maison import choisir_maison
from univers.boutique import afficher_boutique
from utils.texte_utils import afficher_texte
import time

def rencontrer_eleves():

    print()
    afficher_texte("Dans le train pour Poudlard, vous rencontrez plusieurs élèves.")
    print()

    afficher_texte("Ron Weasley :")
    afficher_texte('"Salut ! Moi c\'est Ron."')

    input("")
    print()

    afficher_texte("Hermione Granger :")
    afficher_texte('"Bonjour. Je m\'appelle Hermione, enchantée."')
    input("")
    print()


    afficher_texte("Drago Malefoy :")
    afficher_texte('"Certains élèves ne méritent même pas d\'être ici..."')

    input("Appuyez sur Entrée pour continuer...")

    afficher_texte("Vous avez fait la connaissance de Ron, Hermione, vous avez tous discuté, pendant que le train roulait vers Poudlard.\n au bout d'un moment, le train s'arrête et vous arrivez à destination, \n vous descendez du train et vous vous dirigez vers le château pour la cérémonie de répartition.")
def discours_dumbledore():

    print()
    afficher_texte("===== Grande Salle de Poudlard =====")
    print()

    afficher_texte("Le professeur Dumbledore se lève.")
    print()

    afficher_texte('"Bienvenue à tous à Poudlard !"')

    afficher_texte('"Cette année sera remplie de magie, de mystères et de découvertes."')

    afficher_texte('"Que chaque maison fasse honneur à son nom !"')

def salle_commune(joueur):

    print()
    afficher_texte("===== Salle Commune =====")
    print()
    time.sleep(1)
    print("Vous découvrez la salle commune de", joueur["maison"])
    time.sleep(1)

    afficher_texte("Les autres élèves vous accueillent chaleureusement.")

def resume_joueur(joueur):

    print()
    afficher_texte("===== Résumé du Joueur =====")

    print("Nom :", joueur["nom"])
    time.sleep(1)
    print("Âge :", joueur["age"])
    time.sleep(1)
    print("Maison :", joueur["maison"])
    time.sleep(1)
    print("Argent :", joueur["argent"])

    print()
    afficher_texte("Inventaire :")

    for objet in joueur["inventaire"]:

        print("-", objet)

def lancer_chapitre_2(joueur):

    afficher_texte("\nChapitre 2 : Le chemin de Traverse\n")

    time.sleep(2)
    input("Appuyez sur Entrée pour continuer...")

    afficher_texte("Hagrid vous accompagne au Chemin de Traverse.")
    afficher_texte("vous découvrez de nombreuse boutiques, dont une qui attire votre attention :\nla boutique de baguettes magiques de Ollivander.\n Vous décidez d'y entrer pour acheter vos fournitures\n Voici ce qu'on vous propose : \n")
    print()
    time.sleep(2)
    
    input("Appuyez sur Entrée pour continuer...")
    print("Votre argent :", joueur["argent"], "Gallions")
    print()

    input("Appuyez sur Entrée pour continuer...")

    acheter_fournitures(joueur)
    print("Inventaire :", joueur["inventaire"])
    time.sleep(2)
    afficher_texte("Vous avez acheté vos fournitures, vous retrouvez Hagrid au quai 9 3/4 pour prendre le train pour Poudlard\n Vous montez à bord et vous cherchez une place avec les autres élèves.\n Vous trouvez une place dans un compartiment avec deux élèves\n Ils vous saluent et se présentent :\n")

    rencontrer_eleves()

    #   

    discours_dumbledore()

    choisir_maison(joueur)
    
   
    time.sleep(2)
    resume_joueur(joueur)