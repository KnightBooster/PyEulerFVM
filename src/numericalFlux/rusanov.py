import numpy as np

from physics.physicalFlux import computeEulerFlux
from physics.conversions import convertConservativeToPrimitive

def computeMaxWaveSpeed(leftState, rightState, direction, gamma):
    rhoL, uL, vL, pL = convertConservativeToPrimitive(leftState, gamma)
    rhoR, uR, vR, pR = convertConservativeToPrimitive(rightState, gamma)
    
    aL = np.sqrt(gamma * pL / rhoL)
    aR = np.sqrt(gamma * pR / rhoR)
        
    if direction == 'x':
        return np.maximum(np.abs(uL) + aL, np.abs(uR) + aR)

    elif direction == 'y':
        return np.maximum(np.abs(vL) + aL, np.abs(vR) + aR)

def computeRusanovFlux(leftState, rightState, direction, gamma):

    smax = computeMaxWaveSpeed(leftState, rightState, direction, gamma)

    FL = computeEulerFlux(leftState, direction, gamma)
    FR = computeEulerFlux(rightState, direction, gamma)

    return (0.5 * (FL + FR)) - (0.5 * smax * (rightState - leftState))