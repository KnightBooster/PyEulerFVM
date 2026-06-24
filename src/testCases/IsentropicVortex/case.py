import numpy as np

from physics.conversions import convertPrimitiveToConservative
from .visualizer import visualizeIsentropicVortex
from .ic import initIsentropicVortex

def getCaseConfig():
    physicsConfig = {
        'gamma': 1.4,
        'gravity': 0
    }

    boundaryConfig = {
        'left': {
            'type': 'periodic',
            'value': None
            },
        'right': {
            'type': 'periodic',
            'value': None
            },
        'bottom': {
            'type': 'periodic',
            'value': None
            },
        'top': {
            'type': 'periodic',
            'value': None
            }
    }
    for face in boundaryConfig:
        if boundaryConfig[face]['type'] == 'dirichlet':
            boundaryConfig[face]['value'] = convertPrimitiveToConservative(boundaryConfig[face]['value'], physicsConfig['gamma'])

    domain = {
        'x': (-5.0, 5.0),
        'y': (-5.0, 5.0)
    }

    params = {
        'freestreamU': 1.0,
        'freestreamV': 1.0,
        'freestreamT': 1.0,
        'vortexStrength': 5.0,
        'x0': 0.0,
        'y0': 0.0
    }

    testCaseConfig = {
        'initializer': initIsentropicVortex,
        'timeFrame': (0.0, 100.0),  # (startTime, endTime)
        'boundary': boundaryConfig,
        'physicsConfig': physicsConfig,
        'domain': domain,
        'parameters': params,
        'visualizer': visualizeIsentropicVortex,
    }
    
    return testCaseConfig