import sys

from filmadvisor.runners.statistical_analytics.analytics_repository import (
    get_average_vote,
    get_average_runtime,
    get_average_budget,
    get_average_revenue,
    get_movies_count_by_year,
    get_most_popular_movies,
    get_best_roi,
)

from filmadvisor.runners.statistical_analytics.analytics_printing import (
    print_single_stat,
    print_movies_count_by_year,
    print_most_popular_movies,
    print_roi_movies,
)


def analytics_menu(cursor):
    while True:
        print(" --- ANALYSES & STATISTIQUES --- ")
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
            result = get_average_vote(cursor)
            print_single_stat("Average rating", result)

        elif choice == "2":
            result = get_average_runtime(cursor)
            print_single_stat("Average runtime (minutes)", result)

        elif choice == "3":
            result = get_average_budget(cursor)
            print_single_stat("Average budget", result)

        elif choice == "4":
            result = get_average_revenue(cursor)
            print_single_stat("Average revenue", result)

        elif choice == "5":
            results = get_movies_count_by_year(cursor)
            print_movies_count_by_year(results)

        elif choice == "6":
            results = get_most_popular_movies(cursor)
            print_most_popular_movies(results)

        elif choice == "7":
            results = get_best_roi(cursor)
            print_roi_movies(results)

        elif choice == "8":
            return

        elif choice == "0":
            sys.exit()

        else:
            print("Invalid choice, please try again.")