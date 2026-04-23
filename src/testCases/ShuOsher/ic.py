import numpy as np

from physics.conversions import convertPrimitiveToConservative

def initShuOsher(meshGrid, gamma, parameters):
    x = meshGrid[0]
    y = meshGrid[1]
    
    rhoL, uL, vL, pL = parameters['left']
    rhoR, uR, vR, pR = parameters['right']
    diaphragmLocation = parameters['diaphragmLocation']

    rightDensityFunc = lambda x: rhoR + 0.2 * np.sin(5 * x)

    rho = np.where(x < diaphragmLocation, rhoL, rightDensityFunc(x))
    p = np.where(x < diaphragmLocation, pL, pR)
    u = np.where(x < diaphragmLocation, uL, uR)
    v = np.where(x < diaphragmLocation, vL, vR)
    
    primitiveState = np.array([rho, u, v, p])
    
    return convertPrimitiveToConservative(primitiveState, gamma)