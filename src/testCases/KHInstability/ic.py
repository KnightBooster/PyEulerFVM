import numpy as np
from physics.conversions import convertPrimitiveToConservative

def initKHInstability(meshGrid, gamma, parameters=None):
    x = meshGrid[0]
    y = meshGrid[1]

    delta = 0.025
    perturb = 0.01

    # Density (two layers)
    rho = np.where(y > 0.5, 2.0, 1.0)

    # Smoothed shear velocity
    u = 0.5 * np.tanh((y - 0.5) / delta)

    # Perturbation to trigger instability
    v = perturb * np.sin(4 * np.pi * x)

    # Constant pressure
    p = np.ones_like(x) * 2.5
    
    primitiveState = np.array([rho, u, v, p])

    return convertPrimitiveToConservative(primitiveState, gamma)