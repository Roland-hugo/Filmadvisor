def analytics_menu():
    while True:
        print("\n" + "=" * 40)
        print("ANALYSES & STATISTIQUES")
        print("=" * 40)
        print("1. Average rating")
        print("2. Average runtime")
        print("3. Average budget")
        print("4. Average revenue")
        print("5. Movies count by year")
        print("6. Most popular movies")
        print("7. Best ROI movies")
        print("8. Back")
        print("0. Quit")

        choice = input("Choose an option (0-8): ").strip()

        if choice == "1":
            result = get_average_vote()
            print_single_stat("Average rating", result)

        elif choice == "2":
            result = get_average_runtime()
            print_single_stat("Average runtime (minutes)", result)

        elif choice == "3":
            result = get_average_budget()
            print_single_stat("Average budget", result)

        elif choice == "4":
            result = get_average_revenue()
            print_single_stat("Average revenue", result)

        elif choice == "5":
            results = get_movies_count_by_year()
            print_movies_count_by_year(results)
        
        elif choice == "6":
            results = get_best_roi()
            print_roi_movies(results)

        else:
            print("Invalid choice, please try again.")