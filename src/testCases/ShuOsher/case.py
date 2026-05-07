import numpy as np

from .ic import initShuOsher
from .visualizer import plotShuOsher

def getCaseConfig():
    physicsConfig = {
        'gamma': 1.4,
        'gravity': 0
    }

    boundaryConfig = {
        'left': {
            'type': 'transmissive',
            'value': None
            },
        'right': {
            'type': 'transmissive',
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
        'x': (-5.0, 5.0),
        'y': (0.0, 1.0)
    }

    params = {
        'left': np.array([3.857143, 2.629369, 0, 10.3333]),         # [density, velocity-x, velocity-y, pressure]   # Driver Section Parameters
        'right': np.array([1, 0, 0, 1]),                            # [density, velocity-x, velocity-y, pressure]   # Driven Section Parameters
        'diaphragmLocation': -4.0
    }

    testCaseConfig = {
        'initializer': initShuOsher,
        'timeFrame': (0.0, 2),
        'boundary': boundaryConfig,
        'physicsConfig': physicsConfig,
        'domain': domain,
        'parameters': params,
        'visualizer': plotShuOsher,
    }
    
    return testCaseConfig