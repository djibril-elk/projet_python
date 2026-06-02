from utils.input_utils import demander_nombre 
from utils.texte_utils import afficher_texte
import time

objets = {

    1: {
        "nom" : "Baguette magique",
        "prix" : 35
    },

    2: {
        "nom" : "Robe de sorcier",
        "prix" : 20
    },

    3: {
        "nom" : "Chapeau de sorcier",
        "prix" : 15
    }
}

def afficher_boutique():

    afficher_texte("===== Boutique de Poudlard =====")
    time.sleep(2)

    for id_objet, infos in objets.items(): #objets.items() permet de parcourir les éléments du dictionnaire objets en obtenant à la fois l'identifiant de l'objet (id_objet) et les informations associées à cet objet (infos) pour les afficher dans la boutique

        print(
            id_objet,
            "-",
            infos["nom"],
            ":",
            infos["prix"],
            'Gallions'
        )
        time.sleep(1)

def acheter_objet(joueur):
    afficher_boutique()
    print()
    choix = demander_nombre(
        "choisissez un objet :",
        1, 
        len(objets) # len (objets) permet de déterminer le nombre total d'objets disponibles dans la boutique pour définir la limite supérieure de choix que l'utilisateur peut faire.
    )
    objet = objets[choix]
    prix = objet["prix"]
    if joueur["argent"] >=prix:
        joueur["argent"] -= prix
        joueur["inventaire"].append(objet["nom"])

        afficher_texte("Achat réussi !")
        time.sleep(1)
        print("Vous avez acheté :", objet["nom"])
        print("Argent restant :", joueur["argent"], "Gallions")
        time.sleep(2)
    else : 
        afficher_texte("Vous n'avez pas assez d'argent pour acheter cet objet.")

def acheter_fournitures(joueur):
    continuer = "oui" 
    while continuer == "oui":

        acheter_objet(joueur)

        print ()
        continuer = input("Voulez-vous acheter un autre objet ? (oui/non) : ")

        continuer = continuer.lower() #lower() permet de convertir la réponse de l'utilisateur en minuscules
    print()
    afficher_texte("Fin des achats à la boutique.")


