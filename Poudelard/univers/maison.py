""" Gerer :
    - les maisons
    - leur affichage
    - l'attribution au joueur
"""

from utils.input_utils import demander_nombre
from utils.texte_utils import afficher_texte
import time
maisons = {

    "Gryffondor": {
        "courage": 2,
    },

    "Serdaigle": {
        "intelligence": 2,
    },

    "Serpentard": {
        "ambition": 2,
    },

    "Poufsouffle": {
        "loyaute": 2,
    }
}


def choisir_maison(joueur):

    print()
    afficher_texte("===== Cérémonie de Répartition =====")
    print()

    liste_des_maisons = list(maisons.keys())

    numero = 1

    for maison_name in liste_des_maisons:

        print(numero, "-", maison_name)
        time.sleep(2)

        numero += 1

    print()

    choix = demander_nombre(
        "Entrez le numéro de votre maison : ",
        1,
        4
    )

    maison_choisie = liste_des_maisons[choix - 1]

    
    afficher_texte("Le Choixpeau magique réfléchit...\n ...")
  
    joueur["maison"] = maison_choisie

    time.sleep(2)

    afficher_texte("Le Choixpeau s'exclame :")
    print(maison_choisie + " !!!")

    bonus = maisons[maison_choisie]

    for attribut in bonus:

        joueur["attributs"][attribut] += bonus[attribut]

    print()
    time.sleep(2)
    print("Bonus de maison appliqués !")