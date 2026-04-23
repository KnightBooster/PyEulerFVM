import numpy as np

from physics.conversions import convertPrimitiveToConservative

def initUniformAdvection(meshGrid, gamma, parameters):
    x = meshGrid[0]
    y = meshGrid[1]
        
    rho = 1 + 0.2*np.exp(-((x-0.5)**2+(y-0.5)**2)/0.01)
    p = np.ones_like(x)
    u = np.ones_like(x)
    v = np.ones_like(x)
    
    primitiveState = np.array([rho, u, v, p])
    
    return convertPrimitiveToConservative(primitiveState, gamma)