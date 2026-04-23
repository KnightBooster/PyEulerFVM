import numpy as np

def computeGravitySource(solution, g):
    rho = solution[0]
    rhov = solution[2]

    source = np.zeros_like(solution)

    source[2] = rho * g
    source[3] = rhov * g

    return source