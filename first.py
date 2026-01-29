first_movie = input("enter first movie:  ")
second_movie = input("enter second movie:  ")
third_movie = input("enter third movie:  ")

movie_list = [] 
movie_list.append(first_movie)
movie_list.append(second_movie)
movie_list.append(third_movie)

movie_tuple =  tuple(movie_list)

print("list is ", movie_list)
print(f"tuple is {movie_tuple}")
print(f"the number of movies in the list is {len(movie_list)} ")
print(f"thae first movie in the list is {movie_tuple[0]}")


