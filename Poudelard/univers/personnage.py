from utils.input_utils import demander_texte, demander_nombre
import time
def creer_personnage(): # Déclaration d'une fonction pour créer un personnage
    time.sleep(1)
    nom = demander_texte("Entrez votre nom : ") # Demander à l'utilisateur de saisir son nom en utilisant la fonction demander_texte
    age = demander_nombre("Entrez votre âge : ", 1, 120)

    joueur = { # Créer un dictionnaire pour stocker les informations du joueur
        "nom" : nom, 
        "age" : age,

        "maison" : None, # Ajouter une clé pour la maison du joueur, initialisée à None
        "argent" : 100, # Ajouter une clé pour l'argent du joueur, initialisée à 100
        "inventaire" : [], # Ajouter une clé pour l'inventaire du joueur, initialisée à une liste vide
        "sorts" : [], # stocker les sorts appris
        "attributs" : {
            "courage" : 5,
            "intelligence" : 5,
            "ambition" : 5,
            "loyaute" : 5
        } # Ajouter une clé pour les attributs du joueur, initialisée à un dictionnaire vide
    }
    
    return joueur