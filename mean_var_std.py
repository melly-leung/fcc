import numpy as np

def calculate(list):
    # check conditions
    if len(list) != 9:
        raise ValueError("List must contain nine numbers.")
    else:
        # set up 3x3 Numpy array from list
        a1 = list[0:3]
        a2 = list[3:6]
        a3 = list[6:]
        array = np.vstack([a1, a2, a3])

    # perform summary statistics
        calculations = {
            'mean': [array.mean(0), array.mean(1), array.mean()],
            'variance': [array.var(0), array.var(1), array.var()],
            'standard deviation': [array.std(0), array.std(1), array.std()],
            'max': [array.max(0), array.max(1), array.max()],
            'min': [array.min(0), array.min(1), array.min()],
            'sum': [array.sum(0), array.sum(1), array.sum()]
    }
    return calculations
