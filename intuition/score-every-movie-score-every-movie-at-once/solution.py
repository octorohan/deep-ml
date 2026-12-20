def scores(movies, taste):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # taste: how much you like each genre (a numpy array), the same genres in the same order
    # return how much you'll enjoy each movie: one score per movie
    enjoy = []
    for  i in range(len(movies)):
        total = 0
        for j in range(len(movies[0])):
            total += movies[i][j]*taste[j]
        enjoy.append(total)
    return enjoy
    pass
