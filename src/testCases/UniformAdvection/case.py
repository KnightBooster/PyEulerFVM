from .ic import initUniformAdvection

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
        
    }

    testCaseConfig = {
        'initializer': initUniformAdvection,
        'timeFrame': (0.0, 3),
        'boundary': boundaryConfig,
        'physicsConfig': physicsConfig,
        'domain': domain,
        'parameters': params,
        'directory': 'UniformAdvection'
    }
    
    return testCaseConfig