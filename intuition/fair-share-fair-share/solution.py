def typical(values):
    # values: a list of numbers
    # return one number that stands for the whole list
    total = 0
    for i in range(len(values)):
        total += values[i]
    return total/len(values)
    pass
