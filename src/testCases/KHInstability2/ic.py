import numpy as np
from physics.conversions import convertPrimitiveToConservative

def initKHInstability(meshGrid, gamma, parameters=None):
    x = meshGrid[0]
    y = meshGrid[1]

    # Random number between 0 and 0.01 for perturbation
    delta = 0.025
    perturbation = 0.01
    
    # Density (two layers)
    rho = np.where(np.abs(y) <= 0.25, 2.0, 1.0)

    u = (0.5 * np.tanh((y + 0.25) / delta) - 0.5 * np.tanh((y - 0.25) / delta) - 0.5)

    v = np.sin(2 * np.pi * x) * perturbation
    
    p = np.ones_like(x) * 2.5
    
    primitiveState = np.array([rho, u, v, p])

    return convertPrimitiveToConservative(primitiveState, gamma)