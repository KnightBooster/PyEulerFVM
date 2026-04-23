import numpy as np

from physics.physicalFlux import computeEulerFlux

def computeAveragedFlux(leftState, rightState, direction, gamma):
    FL = computeEulerFlux(leftState, direction, gamma)
    FR = computeEulerFlux(rightState, direction, gamma)

    return (0.5 * (FL + FR))