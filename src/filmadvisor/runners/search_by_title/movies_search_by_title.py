import sys

def search_by_title(cursor):

    while True:

        print("\n--- Movie Search ---")
        print("1. Search movie by title")
        print("2. Return")
        print("0. Quit")

        choice = input("Choose an option (0-2): ")

        if choice == "1":
            title = input("Enter the movie title: ")

            cursor.execute(
                "SELECT title, release_date, vote_average FROM films WHERE title ILIKE %s",
                ('%' + title + '%',)
            )

            results = cursor.fetchall()

            if results:
                print("\nSearch results:")
                for row in results:
                    print(f"{row[0]} - Release: {row[1]} - Rating: {row[2]}")
            else:
                print("No movie found.")

        elif choice == "2":
            return  
        
        elif choice == "0":
            
            sys.exit("Goodbye ! ")

        else:
            print("Invalid choice, please try again.")