import numpy as np
from physics.conversions import convertConservativeToPrimitive

def computeTimeStep(solution, cellWidth, CFL, gamma=1.4):

    epsilon = 1e-8
    rho, u, v, p = convertConservativeToPrimitive(solution, gamma)

    a = np.sqrt(gamma * p / (rho + epsilon))
    if np.any(a <= 0):
        raise ValueError("Non-physical state detected: negative or zero speed of sound")
    
    maxWaveSpeedX = np.max(np.abs(u) + a)
    maxWaveSpeedY = np.max(np.abs(v) + a)

    dt_x = cellWidth[0] / maxWaveSpeedX
    dt_y = cellWidth[1] / maxWaveSpeedY

    dt = CFL * min(dt_x, dt_y)

    return dt
