import numpy as np
from physics.conversions import convertConservativeToPrimitive

def computeTimeStep(solution, cellWidth, CFL, gamma=1.4):

    rho, u, v, p = convertConservativeToPrimitive(solution, gamma)

    try:
        a = np.sqrt(gamma * p / rho)
    except RuntimeWarning:
        print("Warning: Encountered invalid values during sound speed calculation. Check the input solution for physical consistency.")
        print(f"Minimum Density: {np.min(rho)}, Minimum Pressure: {np.min(p)}")

    maxWaveSpeedX = np.max(np.abs(u) + a)
    maxWaveSpeedY = np.max(np.abs(v) + a)

    dt_x = cellWidth[0] / maxWaveSpeedX
    dt_y = cellWidth[1] / maxWaveSpeedY

    dt = CFL * min(dt_x, dt_y)

    return dt
