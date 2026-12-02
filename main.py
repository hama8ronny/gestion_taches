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
    for i, titre in enumerate(taches, start=1):
        print(f"{i}. {titre}")


def rechercher_tache():
    mot = input("Mot-clé : ").strip().lower()
    trouve = False
    for i, titre in enumerate(taches, start=1):
        if mot in titre.lower():
            print(f"{i}. {titre}")
            trouve = True
    if not trouve:
        print("Aucune tâche ne correspond à ce mot-clé.")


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
