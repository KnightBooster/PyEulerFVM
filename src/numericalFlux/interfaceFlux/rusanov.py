import numpy as np

from ..averaging import computeAveragedFlux
from dissipationModels import computeDissipation

def computeRusanovFlux(leftState, rightState, direction, gamma):    
    flux = computeAveragedFlux(leftState, rightState, direction, gamma)
    dissipation = computeDissipation('Rusanov', leftState, rightState, direction, gamma)

    return flux + dissipation