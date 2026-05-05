import numpy as np

from .visualizer import plotSodShockTube
from .ic import initSodShockTube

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
        'x': (0.0, 1.0),
        'y': (0.0, 1.0)
    }

    params = {
        'left': np.array([1.0, 0.0, 0.0, 1.0]),      # [density, velocity-x, velocity-y, pressure]   # Driver Section Parameters
        'right': np.array([0.125, 0.0, 0.0, 0.1]),   # [density, velocity-x, velocity-y, pressure]   # Driven Section Parameters
        'diaphragmLocation': 0.5
    }

    testCaseConfig = {
        'initializer': initSodShockTube,
        'timeFrame': (0.0, 0.2),  # (startTime, endTime)
        'boundary': boundaryConfig,
        'physicsConfig': physicsConfig,
        'domain': domain,
        'parameters': params,
        'visualizer': plotSodShockTube,
    }
    
    return testCaseConfig