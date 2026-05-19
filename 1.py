# Movie Rating System in Python

movies = {}

while True:
    print("\n===== MOVIE RATING SYSTEM =====")
    print("1. Add Movie Rating")
    print("2. View All Ratings")
    print("3. Search Movie")
    print("4. Update Rating")
    print("5. Delete Movie")
    print("6. Exit")

    choice = input("Enter your choice: ")

    # 1. Add movie
    if choice == "1":
        movie_name = input("Enter movie name: ")
        rating = float(input("Enter rating (1 to 5): "))

        movies[movie_name] = rating
        print(f"{movie_name} added successfully!")

    # 2. View all movies
    elif choice == "2":
        if len(movies) == 0:
            print("No movies found!")
        else:
            print("\nMovie Ratings:")
            for movie, rating in movies.items():
                print(f"{movie} --> {rating}/5")

    # 3. Search movie
    elif choice == "3":
        search_movie = input("Enter movie name to search: ")

        if search_movie in movies:
            print(f"{search_movie} rating is {movies[search_movie]}/5")
        else:
            print("Movie not found!")

    # 4. Update rating
    elif choice == "4":
        update_movie = input("Enter movie name to update: ")

        if update_movie in movies:
            new_rating = float(input("Enter new rating: "))
            movies[update_movie] = new_rating
            print("Rating updated successfully!")
        else:
            print("Movie not found!")

    # 5. Delete movie
    elif choice == "5":
        delete_movie = input("Enter movie name to delete: ")

        if delete_movie in movies:
            del movies[delete_movie]
            print("Movie deleted successfully!")
        else:
            print("Movie not found!")

    # 6. Exit
    elif choice == "6":
        print("Thank you for using Movie Rating System!")
        break

    else:
        print("Invalid choice! Please try again.")