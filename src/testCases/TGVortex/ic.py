import numpy as np
from physics.conversions import convertPrimitiveToConservative

def initTGVortex(meshGrid, gamma, parameters):
    x = meshGrid[0]
    y = meshGrid[1]
    
    rho0 = parameters['initialDensity']
    M0 = parameters['initialMachNumber']
    p0 = parameters.get('initialPressure', 1/gamma)

    rho = rho0 * np.ones_like(x)
    p = p0 + ((rho0 * (M0**2)) / 16.0) * (np.cos(2 * x) + np.cos(2 * y))
    u = M0 * np.sin(x) * np.cos(y)
    v = -M0 * np.cos(x) * np.sin(y)    

    primitiveState = np.array([rho, u, v, p])

    return convertPrimitiveToConservative(primitiveState, gamma)