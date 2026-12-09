def wrongness(forecast, actual):
    return sum(((forecast[i] - actual[i])*(forecast[i] - actual[i])) for i in range(len(forecast))) / len(forecast)
