import sqlite3
from filmadvisor.config.constants import DB_PATH
from filmadvisor.data_acces.utils import create_db_if_needed

def menu():
    """Menu interactif pour interroger la DB cinéma"""
    
    # Crée la DB si nécessaire
    create_db_if_needed()

    # Connexion à la DB
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Accueil
    print("Bienvenue à vous, je suis le prompt interactif qui va répondre à vos questions sur le cinéma :) ")
    
    # Prénom
    nom = input("Quel est ton prénom ? ")
    if nom.lower() == "samuel":
        print(f"Salut {nom} !")
    else:
        print(f"Bonjour {nom}, ravi de te rencontrer !")
    
    # Âge
    while True:
        age = input("Quel âge as-tu ? ")
        try:
            age = int(age)
            if age < 1:
                print("Reviens quand tu seras né(e)")
            elif 0 < age < 18:
                print("Tu es jeune et plein d'énergie !")
                break
            elif 18 <= age < 120:
                print("Super ! L'expérience est ton atout.")
                break
            else:
                print("Hmm… tu n'es pas Humain.")
        except ValueError:
            print("Hmm… ça n’a pas l’air d’être un nombre valide.")
            
    print("Maintenant que je te connais un peu mieux parlons cinéma !!")      

    # Menu principal
    while True:
        print("\n--- Menu Cinéma ---")
        print("1. Voir les 5 films les plus populaires")
        print("2. Voir les 5 films les mieux notés")
        print("3. Rechercher un film par titre")
        print("4. Quitter")

        choix = input("Choisis une option (1-4) : ")

        if choix == "1":
            cursor.execute("SELECT title, popularity FROM films ORDER BY popularity DESC LIMIT 5")
            results = cursor.fetchall()
            print("\nTop 5 films les plus populaires :")
            for row in results:
                print(f"{row[0]} (Popularité : {row[1]})")

        elif choix == "2":
            cursor.execute("SELECT title, vote_average FROM films ORDER BY vote_average DESC LIMIT 5")
            results = cursor.fetchall()
            print("\nTop 5 films les mieux notés :")
            for row in results:
                print(f"{row[0]} (Note : {row[1]})")

        elif choix == "3":
            titre = input("Tape le titre du film : ")
            cursor.execute(
                "SELECT title, release_date, vote_average FROM films WHERE title LIKE ?",
                ('%' + titre + '%',)
            )
            results = cursor.fetchall()
            if results:
                print("\nRésultats de la recherche :")
                for row in results:
                    print(f"{row[0]} - Sortie : {row[1]} - Note : {row[2]}")
            else:
                print("Aucun film trouvé.")

        elif choix == "4":
            print("Au revoir !")
            break
        else:
            print("Option invalide, réessaie.")

    # Fermer la connexion
    conn.close()

