"""Application console de gestion des tâches (V1)."""

taches = []  # liste de titres ; le numéro affiché = position + 1


def afficher_menu():
    print("\n=== GESTION DES TÂCHES ===")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Rechercher une tâche")
    print("0. Quitter")


def ajouter_tache():
    titre = input("Titre de la tâche : ").strip()
    if titre == "":
        print("Erreur : le titre ne peut pas être vide.")
        return
    taches.append(titre)
    print("Tâche ajoutée avec succès.")


def afficher_taches():
    if len(taches) == 0:
        print("Aucune tâche ne correspond à ce mot-clé.")
        return
    for i, t in enumerate(taches, 1):
        etat = "Terminée" if t["terminee"] else "À faire"
        print(f"{i}. {t['titre']} [{etat}]")


def rechercher_tache():
    mot = input("Mot-clé : ").strip().lower()
    trouve = False
    for i, titre in enumerate(taches, start=1):
        if mot in titre.lower():
            print(f"{i}. {titre}")
            trouve = True
    if not trouve:
        print("Aucune tâche ne correspond à ce mot-clé.")

def modifier_tache(taches):
    if not taches:
        print("Aucune tâche à modifier.")
        return
    for i, t in enumerate(taches, 1):
        print(f"{i}. {t}")
    try:
        numero = int(input("Numéro de la tâche à modifier : "))
        if 1 <= numero <= len(taches):
            taches[numero - 1] = input("Nouveau titre : ")
            print("Tâche modifiée.")
        else:
            print("Numéro inexistant.")
    except ValueError:
        print("Veuillez entrer un nombre.")

def supprimer_tache(taches):
    if not taches:
        print("Aucune tâche à supprimer.")
        return
    for i, t in enumerate(taches, 1):
        print(f"{i}. {t}")
    try:
        numero = int(input("Numéro de la tâche à supprimer : "))
        if 1 <= numero <= len(taches):
            if input("Confirmer (o/n) ? ").lower() == "o":
                taches.pop(numero - 1)
                print("Tâche supprimée.")
        else:
            print("Numéro inexistant.")
    except ValueError:
        print("Veuillez entrer un nombre.")

def terminer_tache(taches):
    if not taches:
        print("Aucune tâche.")
        return
    try:
        numero = int(input("Numéro de la tâche terminée : "))
        if 1 <= numero <= len(taches):
            taches[numero - 1]["terminee"] = True
            print("Tâche marquée comme terminée.")
        else:
            print("Numéro inexistant.")
    except ValueError:
        print("Veuillez entrer un nombre.")

def main():
    choix = ""
    while choix != "0":
        afficher_menu()
        choix = input("Votre choix : ").strip()
        if choix == "1":
            ajouter_tache()
        elif choix == "2":
            afficher_taches()
        elif choix == "3":
            rechercher_tache()
        elif choix == "0":
            print("Au revoir !")
        else:
            print("Erreur : option invalide.")


if __name__ == "__main__":
    main()
