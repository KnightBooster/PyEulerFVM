import numpy as np

from .conversions import convertConservativeToPrimitive

def computeEulerFlux(conservedState: np.ndarray, direction: str, gamma: float = 1.4):
    rho, u, v, p = convertConservativeToPrimitive(conservedState, gamma)
    rho_E = conservedState[-1]
    
    flux = np.zeros_like(conservedState)

    if direction == 'x':
        # Flux in the x-direction
        flux[0] = rho * u
        flux[1] = (rho * (u**2)) + p
        flux[2] = rho * u * v
        flux[3] = ((rho_E) + p) * u
    elif direction == 'y':
        # Flux in the y-direction
        flux[0] = rho * v
        flux[1] = rho * v * u
        flux[2] = (rho * (v**2)) + p
        flux[3] = ((rho_E) + p) * v

    return flux