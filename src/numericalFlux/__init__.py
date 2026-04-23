from .rusanov import computeRusanovFlux
from .kep import computeKEPFlux
from .keep import computeKEEPFlux
from .averaging import computeAveragedFlux

fluxSchemes = {
    'Rusanov': computeRusanovFlux,
    'KEP': computeKEPFlux,
    'KEEP': computeKEEPFlux,
    'Averaging': computeAveragedFlux
}

def computeNumericalFlux(fluxScheme, leftState, rightState, direction, gamma):
    if fluxScheme not in fluxSchemes:
        raise ValueError(f"Flux scheme '{fluxScheme}' is not implemented.")
    
    return fluxSchemes[fluxScheme](leftState, rightState, direction, gamma)