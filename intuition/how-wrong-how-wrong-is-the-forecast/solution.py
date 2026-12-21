def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    total = 0
    n = len(actual)
    for i in range(n):
        total += (forecast[i] - actual[i])**2
    return total/n
    pass
