import numpy as np

def accuracy_score(y_true, y_pred):
    return np.sum(abs(y_true - y_pred) <= 0.5) / len(y_true)