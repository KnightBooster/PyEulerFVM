import numpy as np

from physics.conversions import convertPrimitiveToConservative
from .ic import initTGVortex
from .visualizer import visualizeTGVortex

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
            'type': 'periodic',
            'value': None
            },
        'top': {
            'type': 'periodic',
            'value': None
            }
    }

    domain = {
        'x': (0.0, 2 * np.pi),
        'y': (0.0, 2 * np.pi)
    }

    params = {
        'initialDensity': 1.0,
        'initialMachNumber': 0.05,
        'initialPressure': 1.0 / physicsConfig['gamma']
    }

    standardizedTime = 10
    endTime = standardizedTime / params['initialMachNumber']

    testCaseConfig = {
        'initializer': initTGVortex,
        'timeFrame': (0.0, endTime),
        'boundary': boundaryConfig,
        'physicsConfig': physicsConfig,
        'domain': domain,
        'parameters': params,
        'visualizer': visualizeTGVortex
    }
    
    return testCaseConfig