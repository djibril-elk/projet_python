def demander_texte(message): # Déclaration d'une fonction pour demander du texte à l'utilisateur
    texte = ""
    while texte == "":
        texte = input(message).strip()
    return texte

def demander_nombre(message, min_val=None, max_val=None):
    while True:

        try:
            nombre = input(message) # saisir un nombre
            nombre = int(nombre) # convertir le nombre en entier
            if min_val is not None : 
                if nombre < min_val: # vérifier si le nombre est inférieur à la valeur minimale
                    print("Le nombre est trop petit") # afficher un message d'erreur
                    continue    # retourne au début de la boucle pour demander à nouveau
                if max_val is not None : # vérifier si le nombre est supérieur à la valeur maximale
                    if nombre > max_val:
                        print("Le nombre est trop grand")
                        continue    # retourne au début de la boucle pour demander à nouveau
            return nombre # retourner le nombre valide       
        except:
            print("Erreur : Veuillez entrer un nombre valide.")
    
