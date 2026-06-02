import json
import random
from utils.texte_utils import afficher_texte
import time
# chapitre 3 : les cours de magie
# - apprentissage des sorts
# - duels magiques
# - quiz magique
# - sauvegarde de la progression du joueur


def charger_sorts():
    with open("data/sorts.json", "r", encoding="utf-8") as fichier:
        # ouvre fichier sorts.json 
        # r = mode lecture 
        # gère correctement :
            #accents,
            #caractères spéciaux.

        sorts = json.load(fichier) #load convertit le contenu fichier JSON en une liste 

    return sorts

def afficher_sorts(): # Affiche les sorts disponibles dans le jeu

    sorts = charger_sorts()

    print("===== SORTS DISPONIBLES =====")

    for sort in sorts:

        print(
            "-",
            sort["nom"],
            "(" + sort["type"] + ")"
        )



def apprendre_sort(joueur): # Permet au joueur d'apprendre de nouveaux sorts

    sorts = charger_sorts()

    print()
    print("===== APPRENTISSAGE DES SORTS =====")

    numero = 1

    for sort in sorts:

        print(
            numero,
            "-",
            sort["nom"],
            "(" + sort["type"] + ")"
        )

        numero += 1

    time.sleep(1)
    print()
    print("Vous pouvez apprendre jusqu'à 3 sorts. Choisissez judicieusement !")
    time.sleep(2)

    compteur = 0

    while compteur < 3:

        choix = int(input("Choisissez un numéro de sort : "))

        if choix >= 1 and choix <= len(sorts):

            sort_choisi = sorts[choix - 1]

            nom_sort = sort_choisi["nom"]

            if nom_sort not in joueur["sorts"]:

                joueur["sorts"].append(nom_sort)

                print("Sort appris :", nom_sort)

                compteur += 1

            else:

                print("Vous connaissez déjà ce sort.")

        else:

            print("Choix invalide.")





def duel_magique(joueur): # Permet au joueur de participer à un duel magique contre un adversaire

    afficher_texte(
        "Des duels magiques sont organisés dans la cour de Poudlard."
    )

    afficher_texte(
        "Vous décidez de participer à un duel pour tester vos compétences."
    )

    print()

    afficher_texte("===== DUEL MAGIQUE =====")

    ennemi = "Drago Malefoy"

    afficher_texte(f"Votre adversaire est : {ennemi}")

    print()

    afficher_texte("Vos sorts :")

    numero = 1

    for sort in joueur["sorts"]: # Affiche les sorts que le joueur a appris

        afficher_texte(f"{numero} - {sort}")

        numero += 1

    print()


    choix = int(input("Quel sort voulez-vous utiliser ? : "))

    if choix >= 1 and choix <= len(joueur["sorts"]):

        sort_utilise = joueur["sorts"][choix - 1]

        print()

        afficher_texte(f"Vous utilisez {sort_utilise} !")

        afficher_texte("Le sort touche l'adversaire !")

        afficher_texte("Vous remportez le duel magique !")

    else:

        print()

        afficher_texte("Vous ne connaissez pas ce sort...")

        afficher_texte("Le duel est perdu.")

def sauvegarder_joueur(joueur): # Sauvegarde la progression du joueur dans un fichier JSON

    with open("data/joueur.json", "w", encoding="utf-8") as fichier: # ouvre le fichier joueur.json en mode écriture (w) et gère correctement les accents et caractères spéciaux

        json.dump(joueur, fichier, indent=4, ensure_ascii=False) # dump convertit le dictionnaire joueur en format JSON et l'écrit dans le fichier

    print()
    print("Progression sauvegardée !")

def charger_questions(): # Charge les questions du quiz magique à partir d'un fichier JSON

    with open("data/quiz_magie.json", "r", encoding="utf-8") as fichier:

        questions = json.load(fichier)

    return questions

def quiz_magique(joueur): # Permet au joueur de participer à un quiz magique pour tester ses connaissances en magie

    questions = charger_questions()

    score = 0
    time.sleep(1)
    print()
    print("Après la session de duel, vous participez à un quiz magique pour tester vos connaissances en magie.")
    print()
    print("===== QUIZ MAGIQUE =====")

    numero = 1

    for question in questions[:4]:

        print()
        print(numero, "-", question["question"])

        reponse = input("Votre réponse : ")

        reponse = reponse.lower()

        bonne_reponse = question["reponse"].lower()

        if reponse == bonne_reponse:

            print("Bonne réponse !")

            score += 25

        else:

            print("Mauvaise réponse.")
            print("Réponse attendue :", question["reponse"])

        numero += 1

    print()
    print("Score final :", score)

    joueur["argent"] += score

    print("Vous gagnez", score, "Gallions !")

def lancer_chapitre_3(joueur): 

    print()
    print("===== Chapitre 3 : Les cours de magie =====")
    time.sleep(2)
    
    print()

    apprendre_sort(joueur)

    print()
    print("Vos sorts appris :")
    print(joueur["sorts"])

    duel_magique(joueur)

    quiz_magique(joueur)