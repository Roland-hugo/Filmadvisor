def search_by_title():
    choix = input("Choisis une option (1-2) : ")
    if choix == "1":
        titre = input("Tape le titre du film : ")
        cursor.execute("SELECT title, release_date, vote_average FROM films WHERE title ILIKE %s",
                    ('%' + titre + '%',))
        results = cursor.fetchall()
        if results:
            print("\nRésultats de la recherche :")
            for row in results:
                print(f"{row[0]} - Sortie : {row[1]} - Note : {row[2]}")
            else:
                print("Aucun film trouvé.") 
    elif choix == "2":
        return  
    return 
