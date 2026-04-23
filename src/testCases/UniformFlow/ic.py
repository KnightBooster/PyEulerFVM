import numpy as np

from physics.conversions import convertPrimitiveToConservative

def initUniformFlow(meshGrid, gamma, parameters=None):
    x = meshGrid[0]
    y = meshGrid[1]

    rho0 = parameters['rho']
    p0 = parameters['p']
    u0 = parameters['u']
    v0 = parameters['v']

    rho = rho0 * np.ones_like(x)
    p = p0 * np.ones_like(x)
    u = u0 * np.ones_like(x)
    v = v0 * np.ones_like(x)
    
    primitiveState = np.array([rho, u, v, p])

    return convertPrimitiveToConservative(primitiveState, gamma)
    
    