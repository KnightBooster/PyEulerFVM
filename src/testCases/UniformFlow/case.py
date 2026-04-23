from .ic import initUniformFlow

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

    domain = {
        'x': (0.0, 1.0),
        'y': (0.0, 1.0)
    }

    params = {
        'rho': 1.0,
        'p': 1.0,
        'u': 1.0,
        'v': 0.5
    }
        

    testCaseConfig = {
        'initializer': initUniformFlow,
        'timeFrame': (0.0, 5),
        'boundary': boundaryConfig,
        'physicsConfig': physicsConfig,
        'domain': domain,
        'parameters': params,
        'directory': 'UniformFlow'
    }
    
    return testCaseConfig