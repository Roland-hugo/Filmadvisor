from filmadvisor.runners.cinema_menu import menu
from filmadvisor.data_access.cinema_db import create_db_if_needed

def main():
    
    # Crée la DB si elle n'existe pas
    create_db_if_needed()

    # Lance le menu interactif
    menu()

if __name__ == "__main__":
    main()
