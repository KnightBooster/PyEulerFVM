import numpy as np

from physics.conversions import convertPrimitiveToConservative
from .ic import initRTInstability
from .visualizer import plotDensity

def getCaseConfig():
    physicsConfig = {
        'gamma': 5 / 3,
        'gravity': 1
    }

    boundaryConfig = {
        'left': {
            'type': 'reflective',
            'value': None
            },
        'right': {
            'type': 'reflective',
            'value': None
            },
        'bottom': {
            'type': 'dirichlet',
            'value': np.array((2.0, 0.0, 0.0, 1.0))  # Format: [density, velocity_x, velocity_y, pressure]
            },
        'top': {
            'type': 'dirichlet',
            'value': np.array((1.0, 0.0, 0.0, 2.5))  # Format: [density, velocity_x, velocity_y, pressure]
            }
    }
    for face in boundaryConfig:
        if boundaryConfig[face]['type'] == 'dirichlet':
            boundaryConfig[face]['value'] = convertPrimitiveToConservative(boundaryConfig[face]['value'], physicsConfig['gamma'])

    domain = {
        'x': (0.0, 0.25),
        'y': (0.0, 1.0)
    }

    params = {
    }

    testCaseConfig = {
        'initializer': initRTInstability,
        'timeFrame': (0.0, 1.94),
        'boundary': boundaryConfig,
        'physicsConfig': physicsConfig,
        'domain': domain,
        'parameters': params,
        'visualizer': plotDensity,
    }
    
    return testCaseConfig