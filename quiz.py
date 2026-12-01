# Projet final

import json
import random

# Noms des fichiers
FICHIER_QUESTIONS = "questions.json"
NIVEAUX = {1: "facile", 2: "moyen", 3: "difficile"}
NB_QUESTIONS = 4




def charger_questions():

    try:
        with open(FICHIER_QUESTIONS, "r", encoding="utf-8") as fichier:
            questions = json.load(fichier)
    except FileNotFoundError:
        print("Erreur : le fichier", FICHIER_QUESTIONS, "est introuvable.")
        return []
    except json.JSONDecodeError:
        print("Erreur : le fichier", FICHIER_QUESTIONS, "est corrompu (JSON invalide).")
        return []

    # Le fichier est lisible, mais il peut être vide
    if not isinstance(questions, list) or len(questions) == 0:
        print("Erreur : le fichier", FICHIER_QUESTIONS, "est vide.")
        return []

    return questions


def demander_nombre(message, minimum, maximum):

    while True:
        try:
            nombre = int(input(message))
            if minimum <= nombre <= maximum:
                return nombre
            print("Choix invalide : entrez un nombre entre", minimum, "et", maximum, ".")
        except ValueError:
            print("Entrée invalide : entrez un nombre.")


def choisir_niveau():

    print("\n--- CHOISISSEZ UN NIVEAU DE DIFFICULTÉ ---")
    for numero, nom in NIVEAUX.items():
        print(str(numero) + ". " + nom)
    choix = demander_nombre("Entrez votre choix (1, 2 ou 3) : ", 1, 3)
    return NIVEAUX[choix]


def selectionner_questions(questions, niveau):

    # Filtrage : compréhension de liste sur le niveau
    questions_du_niveau = [q for q in questions if q.get("niveau") == niveau]

    if len(questions_du_niveau) == 0:
        return []

    # random.sample ne répète jamais une question
    nombre = min(NB_QUESTIONS, len(questions_du_niveau))
    return random.sample(questions_du_niveau, nombre)



# Fonctions


def jouer():

    questions = charger_questions()
    if len(questions) == 0:
        return  # l'erreur a déjà été affichée

    niveau = choisir_niveau()
    choisies = selectionner_questions(questions, niveau)

    if len(choisies) == 0:
        print("Aucune question disponible pour le niveau", niveau, ".")
        return

    print("\n--- Questions sélectionnées (niveau :", niveau.upper(), ") ---")
    for numero, question in enumerate(choisies, start=1):
        print(str(numero) + ". " + question["enonce"])




def menu_principal():
    """Boucle"""
    while True:
        print("\n=== MENU PRINCIPAL ===")
        print("1. Jouer au Quiz")
        print("2. Voir les scores (triés par niveau)")
        print("3. Quitter")
        choix = demander_nombre("Entrez votre choix (1-3) : ", 1, 3)

        if choix == 1:
            jouer()
        elif choix == 2:
            voir_scores()
        else:
            print("Au revoir!")
            break


# Point d'entrée du programme
if __name__ == "__main__":
    menu_principal()
