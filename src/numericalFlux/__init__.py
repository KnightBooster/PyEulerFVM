from reconstruction import applyReconstruction

from .averaging import computeAveragedFlux

from .interfaceFlux.rusanov import computeRusanovFlux
from .interfaceFlux.kep import computeRiemannKEPFlux
from .interfaceFlux.roe import computeRoeFlux

from .centralFlux.kep import computeKEPFlux
from .centralFlux.keep import computeKEEPFlux
from .centralFlux.fourthOrderKEP import computeFourthOrderKEPFlux
from .centralFlux.fourthOrderKEEP import computeFourthOrderKEEPFlux

fluxSchemes = {
    'Averaging': {
        'function': computeAveragedFlux,
        'type': 'Interface',
        'ghostCellCount': 1,
        'displayName': 'Simple Averaging',
        'description': 'Second-order central averaging flux based on the arithmetic mean of the left and right states.'
    },
    'Rusanov': {
        'function': computeRusanovFlux,
        'type': 'Interface',
        'ghostCellCount': 1,
        'displayName': 'Rusanov (Local Lax-Friedrichs)',
        'description': 'First-order Rusanov (local Lax-Friedrichs) flux that adds numerical dissipation proportional to the maximum wave speed.'
    },
    'RKEP': {
        'function': computeRiemannKEPFlux,
        'type': 'Interface',
        'ghostCellCount': 1,
        'displayName': 'KEP-based Riemann Solver',
        'description': 'Riemann solver based on the KEP scheme.'
    },
    'Roe': {
        'function': computeRoeFlux,
        'type': 'Interface',
        'ghostCellCount': 1,
        'displayName': 'Roe\'s Approximate Riemann Solver',
        'description': 'Roe\'s approximate Riemann solver that uses a linearized Jacobian based on Roe averages to compute the flux.'
    },
    'KEP': {
        'function': computeKEPFlux,
        'type': 'Central',
        'ghostCellCount': 1,
        'displayName': 'Second-Order KEP Flux',
        'description': 'Second-order KEP flux based on the central average of the states on the left and right sides of the interface.'
    },
    'KEEP': {
        'function': computeKEEPFlux,
        'type': 'Central',
        'ghostCellCount': 1,
        'displayName': 'Second-Order KEEP Flux',
        'description': 'Second-order KEP flux with better handling of energy terms by splitting the energy flux into kinetic and internal energy components.'
    },
    'FourthOrderKEP': {
        'function': computeFourthOrderKEPFlux,
        'type': 'Central',
        'ghostCellCount': 2,
        'displayName': 'Fourth-Order KEP Flux',
        'description': 'Fourth-order KEP flux based on a higher-order reconstruction of the flux.'
    },
    'FourthOrderKEEP': {
        'function': computeFourthOrderKEEPFlux,
        'type': 'Central',
        'ghostCellCount': 2,
        'displayName': 'Fourth-Order KEEP Flux',
        'description': 'Fourth-order KEP flux with better handling of energy terms by splitting the energy flux into kinetic and internal energy components.'
    },

}

def computeNumericalFlux(solverConfig, solution, direction, ghostCellCount, gamma):
    fluxScheme = solverConfig['numericalFluxScheme']   
    if fluxScheme not in fluxSchemes:
        raise ValueError(f"Flux scheme '{fluxScheme}' is not implemented.")
    
    if fluxSchemes[fluxScheme]['type'] == 'Interface':
        leftState, rightState = applyReconstruction(
            method=solverConfig['reconstructionMethod'],
            solution=solution,
            ghostCellCount=ghostCellCount,
            direction=direction,
            limiter=solverConfig['slopeLimiter'],
            gamma=gamma
        )
        flux = fluxSchemes[fluxScheme]['function'](leftState, rightState, direction, gamma)
    elif fluxSchemes[fluxScheme]['type'] == 'Central':
        flux = fluxSchemes[fluxScheme]['function'](solution, direction, ghostCellCount, gamma)
    
    return flux