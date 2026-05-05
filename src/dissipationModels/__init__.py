import numpy as np

from .rusanov import computeRusanovDissipation

dissipationModels = {
    'Rusanov': computeRusanovDissipation
}

def computeDissipation(model, leftState, rightState, direction, gamma):
    if model is None or model == 'None':
        return np.zeros_like(leftState)
    elif model in dissipationModels:
        return dissipationModels[model](leftState, rightState, direction, gamma)
    else:
        raise ValueError(f"Dissipation model '{model}' not implemented")