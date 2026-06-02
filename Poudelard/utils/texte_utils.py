import time


def afficher_texte(texte):

    for caractere in texte:

        print(caractere, end="", flush=True)

        time.sleep(0.05)

    print()