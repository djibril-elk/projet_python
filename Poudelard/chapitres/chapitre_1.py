from univers.personnage import creer_personnage

from utils.texte_utils import afficher_texte
import time

# Chapitre 1 : Le début de l'aventure
# Ce chapitre introduit le joueur dans l'univers de Poudlard, 
# créer son personnage vivre les premières étapes de son aventure.
def introduction():
    print()
    afficher_texte("Bienvenue dans l'univers de Poudlard !")
    print("================================")
    afficher_texte("== Chapitre 1 : Le début de l'aventure ==")
    print("================================")

    input("Appuyez sur Entrée pour continuer...")

def recevoir_lettre():

    print()
    afficher_texte("Un matin, vous recevez une mystérieuse lettre par hibou.\nC'est une invitation à rejoindre l'école de sorcellerie de Poudlard !")
    print()
    time.sleep(2)
    input("Appuyez sur Entrée pour continuer...")

    print()
    choix = input("Acceptez-vous l'invitation ? (oui/non) : ")

    if choix.lower() != "oui":# lower() pour convertir la réponse en minuscules et éviter les problèmes de casse

        afficher_texte("Vous refusez l'invitation...")
        afficher_texte("Fin du jeu.")

        return False

    else:

        print()
        afficher_texte("Vous acceptez l'invitation et vous vous préparez à partir pour Poudlard.")

        return True

def rencontrer_hagrid(joueur):
    print()
    afficher_texte("Tout content, vous vous appretez à preparer vos affaires pour votre nouvel aventure.\nTout d'un coup, on toque à votre porte\nVous ouvrez la porte et vous appercevez un géant barbu en face de vous.")
    print()

    afficher_texte('"Bonjour", dit-il.')
    afficher_texte("Je suis Hagrid, Félicitations, tu as été accepté à Poudlard !\n Je suis là pour t'accompagner")

    print()
    afficher_texte("Bienvenue à Poudlard  " + joueur["nom"] + "!")
    time.sleep(2)
    input("Appuyez sur Entrée pour continuer...")


def lancer_chapitre_1():

    introduction()
    print()
    afficher_texte("== Création de votre personnage ==")
    print()

    time.sleep(2)
    joueur = creer_personnage()

    

    recevoir_lettre()
    
    


    rencontrer_hagrid(joueur)
    print()
    afficher_texte("==Résumé de votre personnage :==")
    print()
    time.sleep(2)

    print("Nom :", joueur["nom"])
    time.sleep(2)
    print("Âge :", joueur["age"])
    time.sleep(2)
    # print("Maison :", joueur["maison"])

    print()
    input("Appuyez sur Entrée pour continuer...")
    
    print()
    afficher_texte("Attributs :")
    time.sleep(2)
    
    for attribut, valeur in joueur["attributs"].items(): # Parcourir les attributs du joueur et les afficher en utilisant une boucle for pour itérer sur les éléments du dictionnaire des attributs
        afficher_texte(f"{attribut.capitalize()} : {valeur}") # capitalize() pour mettre la première lettre de l'attribut en majuscule et afficher la valeur correspondante
    input("Appuyez sur Entrée pour continuer...")
       

    return joueur


