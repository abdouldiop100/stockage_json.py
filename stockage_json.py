import json

FICHIER = "data.json"


def lire():
    
    try:
        f = open(FICHIER, "r")
        data = json.load(f)
        f.close()
        return data
    except:
        
        return {}


def ecrire(data):
    
    try:
        f = open(FICHIER, "w")
        json.dump(data, f)
        f.close()
    except:
        print("Erreur lors de l'écriture")


def ajouter(cle, valeur):
    data = lire()
    data[cle] = valeur
    ecrire(data)


def lire_valeur(cle):
    data = lire()
    if cle in data:
        return data[cle]
    else:
        return None


def supprimer(cle):
    data = lire()
    if cle in data:
        del data[cle]
        ecrire(data)