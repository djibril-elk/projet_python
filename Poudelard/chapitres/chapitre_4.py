import random
from utils.texte_utils import afficher_texte

# chapitre 4 : match de quidditch
# - création des équipes
# - déroulement du match
# - score et résultat final
# - récompenses pour le joueur
def creer_equipe(nom_maison, nom_joueur):

    # Création des informations de l'équipe
    equipe = {
        "nom": nom_maison,
        "score": 0,
        "buts": 0,
        "arrets": 0,
        "vifdor": False,
        "joueurs": [
            nom_joueur + " (Attrapeur)",
            "Chasseur 1",
            "Chasseur 2",
            "Gardien",
            "Batteur"
        ]
    }

    return equipe


def afficher_equipe(equipe):

    # Affiche les joueurs de l'équipe
    afficher_texte(f"Équipe de {equipe['nom']} :")

    for joueur in equipe["joueurs"]:

        afficher_texte(f"- {joueur}")


def choisir_adversaire(maison_joueur):

    # Choisit une maison adverse différente de celle du joueur
    maisons = ["Gryffondor", "Serdaigle", "Serpentard", "Poufsouffle"]

    adversaire = random.choice(maisons)

    while adversaire == maison_joueur:

        adversaire = random.choice(maisons)

    return adversaire


def tentative_marquer(equipe_attaque, equipe_defense):

    # Détermine aléatoirement si une attaque réussit
    chance = random.randint(1, 10)

    if chance >= 6:

        equipe_attaque["score"] += 10
        equipe_attaque["buts"] += 1

        afficher_texte(
            f"{equipe_attaque['nom']} marque un but ! +10 points"
        )

    else:

        equipe_defense["arrets"] += 1

        afficher_texte(
            f"{equipe_defense['nom']} bloque l'attaque !"
        )


def apparition_vifdor():

    # Petite chance de voir apparaître le Vif d'Or
    chance = random.randint(1, 6)

    if chance == 6:

        return True

    return False


def attraper_vifdor(equipe_1, equipe_2):

    # Choisit au hasard l'équipe qui attrape le Vif d'Or
    gagnant = random.choice([equipe_1, equipe_2])

    gagnant["score"] += 150
    gagnant["vifdor"] = True

    afficher_texte("Le Vif d'Or apparaît !")

    afficher_texte(
        f"{gagnant['nom']} attrape le Vif d'Or ! +150 points"
    )

    return gagnant


def afficher_score(equipe_1, equipe_2):

    # Affiche le score actuel du match
    print()

    afficher_texte("===== SCORE ACTUEL =====")

    afficher_texte(
        f"{equipe_1['nom']} : {equipe_1['score']} points"
    )

    afficher_texte(
        f"{equipe_2['nom']} : {equipe_2['score']} points"
    )

    print()


def resultat_final(joueur, equipe_joueur, equipe_adverse):

    # Affiche le résultat final et récompense le joueur
    print()

    afficher_texte("===== RÉSULTAT FINAL =====")

    afficher_score(equipe_joueur, equipe_adverse)

    if equipe_joueur["score"] > equipe_adverse["score"]:

        afficher_texte(
            f"{equipe_joueur['nom']} remporte le match !"
        )

        joueur["argent"] += 50

        afficher_texte(
            "Vous gagnez 50 Gallions !"
        )

    elif equipe_joueur["score"] < equipe_adverse["score"]:

        afficher_texte(
            f"{equipe_adverse['nom']} remporte le match..."
        )

    else:

        afficher_texte("Match nul !")

    print()

    afficher_texte(
        f"Argent actuel : {joueur['argent']} Gallions"
    )


def match_quidditch(joueur):

    # Création des deux équipes
    maison_joueur = joueur["maison"]

    maison_adverse = choisir_adversaire(maison_joueur)

    equipe_joueur = creer_equipe(
        maison_joueur,
        joueur["nom"]
    )

    equipe_adverse = creer_equipe(
        maison_adverse,
        "Attrapeur adverse"
    )

    print()

    afficher_texte(
        "===== CHAPITRE 4 : MATCH DE QUIDDITCH ====="
    )

    afficher_texte(
        f"Match : {maison_joueur} contre {maison_adverse}"
    )

    # Déroulement du match sur plusieurs tours
    tour = 1

    match_termine = False

    while tour <= 10 and match_termine == False:

        afficher_texte(f"===== TOUR {tour} =====")

        tentative_marquer(
            equipe_joueur,
            equipe_adverse
        )

        tentative_marquer(
            equipe_adverse,
            equipe_joueur
        )

        afficher_score(
            equipe_joueur,
            equipe_adverse
        )

        # Vérifie si le Vif d'Or apparaît
        if apparition_vifdor():

            attraper_vifdor(
                equipe_joueur,
                equipe_adverse
            )

            match_termine = True

        else:

            afficher_texte(
                "Le Vif d'Or reste introuvable..."
            )

        tour += 1

    resultat_final(
        joueur,
        equipe_joueur,
        equipe_adverse
    )


def lancer_chapitre_4(joueur):

    # Lance le chapitre complet
    match_quidditch(joueur)

    print()

    afficher_texte(
        "Fin du Chapitre 4."
    )