def print_single_stat(label, value):
    print("\n" + "=" * 50)
    print(label)
    print("=" * 50)

    if value is None:
        print("No data available.")
    else:
        if isinstance(value, float):
            print(f"{value:.2f}")
        else:
            print(value)


def print_movies_count_by_year(results):
    print("\n" + "=" * 50)
    print("Movies count by year")
    print("=" * 50)

    if not results:
        print("No data available.")
        return

    for year, count in results:
        print(f"{int(year)} : {count} movie(s)")


def print_top_rated_movies(results):
    print("\n" + "=" * 50)
    print("Top rated movies")
    print("=" * 50)

    if not results:
        print("No results.")
        return

    for i, (title, release_date, vote_average) in enumerate(results, start=1):
        print(f"{i}. {title} | Release: {release_date} | Rating: {vote_average}")


def print_most_popular_movies(results):
    print("\n" + "=" * 50)
    print("Most popular movies")
    print("=" * 50)

    if not results:
        print("No results.")
        return

    for i, (title, release_date, popularity) in enumerate(results, start=1):
        print(f"{i}. {title} | Release: {release_date} | Popularity: {popularity}")
        

def print_roi_movies(results):
    print("\n" + "=" * 50)
    print("Top ROI Movies")
    print("=" * 50)

    if not results:
        print("No results.")
        return

    for i, (title, release_date, budget, revenue, roi) in enumerate(results, start=1):
        print(f"{i}. {title} | Release: {release_date} | Budget: {budget} | Revenue: {revenue} | ROI: {roi}")