from reconstruction import applyReconstruction

from .averaging import computeAveragedFlux
from .rusanov import computeRusanovFlux
from .kep import computeKEPFlux
from .keep import computeKEEPFlux
from .fourthOrderKEP import computeFourthOrderKEPFlux
from .fourthOrderKEEP import computeFourthOrderKEEPFlux

fluxSchemes = {
    'Averaging': {
        'function': computeAveragedFlux,
        'type': 'RiemannSolver',
        'ghostCellCount': 1,
    },
    'Rusanov': {
        'function': computeRusanovFlux,
        'type': 'RiemannSolver',
        'ghostCellCount': 1,
    },
    'KEP': {
        'function': computeKEPFlux,
        'type': 'CellValuesBased',
        'ghostCellCount': 1,
    },
    'KEEP': {
        'function': computeKEEPFlux,
        'type': 'CellValuesBased',
        'ghostCellCount': 1,
    },
    'FourthOrderKEP': {
        'function': computeFourthOrderKEPFlux,
        'type': 'CellValuesBased',
        'ghostCellCount': 2,
    },
    'FourthOrderKEEP': {
        'function': computeFourthOrderKEEPFlux,
        'type': 'CellValuesBased',
        'ghostCellCount': 2,
    },
}

def computeNumericalFlux(solverConfig, solution, direction, ghostCellCount, gamma):
    fluxScheme = solverConfig['numericalFluxScheme']   
    if fluxScheme not in fluxSchemes:
        raise ValueError(f"Flux scheme '{fluxScheme}' is not implemented.")
    
    if fluxSchemes[fluxScheme]['type'] == 'RiemannSolver':
        leftState, rightState = applyReconstruction(
            method=solverConfig['reconstructionMethod'],
            solution=solution,
            ghostCellCount=ghostCellCount,
            direction=direction,
            limiter=solverConfig['slopeLimiter'],
            gamma=gamma
        )
        flux = fluxSchemes[fluxScheme]['function'](leftState, rightState, direction, gamma)
    elif fluxSchemes[fluxScheme]['type'] == 'CellValuesBased':
        flux = fluxSchemes[fluxScheme]['function'](solution, direction, ghostCellCount, gamma)
    
    return flux