def print_films_table(rows):

    if not rows:
        print("\nNo movies found.\n")
        return

    print("\nResults:\n")

    for r in rows[:50]:
        print(
            f"- {r[1]} ({r[2]}) | rating={r[3]} | popularity={r[4]} | runtime={r[7]} min | genres={r[8]}"
        )

    print()