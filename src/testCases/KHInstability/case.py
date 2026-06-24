import numpy as np

from physics.conversions import convertPrimitiveToConservative
from .ic import initKHInstability
from .visualizer import plotDensity

def getCaseConfig():
    physicsConfig = {
        'gamma': 5 / 3,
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
            'type': 'reflective',
            'value': None
            },
        'top': {
            'type': 'reflective',
            'value': None
            }
    }
    for face in boundaryConfig:
        if boundaryConfig[face]['type'] == 'dirichlet':
            boundaryConfig[face]['value'] = convertPrimitiveToConservative(boundaryConfig[face]['value'], physicsConfig['gamma'])

    domain = {
        'x': (-2.0, 2.0),
        'y': (0.0, 1.0)
    }

    params = {
    }

    testCaseConfig = {
        'initializer': initKHInstability,
        'timeFrame': (0.0, 2.0),
        'boundary': boundaryConfig,
        'physicsConfig': physicsConfig,
        'domain': domain,
        'parameters': params,
        'visualizer': plotDensity,
    }
    
    return testCaseConfig