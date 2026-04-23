import numpy as np
from physics.conversions import convertPrimitiveToConservative

def initRTInstability(meshGrid, gamma, parameters=None):
    x = meshGrid[0]
    y = meshGrid[1]

    rho = np.where(y < 0.5, 2.0, 1.0)
    p = np.where(y < 0.5, 1 + (2 * y), y + 1.5)
    a = np.sqrt(gamma * p / rho)
    u = np.zeros_like(x)
    v = -0.025 * np.cos(8 * np.pi * x) * a  
    # v =  np.zeros_like(x)  
    
    primitiveState = np.array([rho, u, v, p])

    return convertPrimitiveToConservative(primitiveState, gamma)
    