from .piecewiseConstant import reconstructPiecewiseConstant
from .linearPolynomial import reconstructLinearPolynomial
from .quadraticPolynomial import reconstructQuadraticPolynomial
from .fourthOrder import reconstructFourthOrder

from .weno3 import reconstructWENO3

from physics.conversions import convertConservativeToPrimitive, convertPrimitiveToConservative

from .slopeLimiters import slopeLimiterTypes

reconstructionSchemes = {
    "PiecewiseConstant": {
        'function': reconstructPiecewiseConstant,
        'ghostCellCount': 1,
    },
    "LinearPolynomial": {
        'function': reconstructLinearPolynomial,
        'ghostCellCount': 2,
    },
    'QuadraticPolynomial': {
        'function': reconstructQuadraticPolynomial,
        'ghostCellCount': 2,
    },
    "WENO-3": {
        'function': reconstructWENO3,
        'ghostCellCount': 2,
    },
    "FourthOrder": {
        'function': reconstructFourthOrder,
        'ghostCellCount': 3,
    },
}

def applyReconstruction(method, solution, ghostCellCount, direction, limiter=None, gamma=1.4):
    if method not in reconstructionSchemes:
        raise ValueError(f"Reconstruction method '{method}' not implemented")

    if limiter not in ['None', None]:
        if limiter not in slopeLimiterTypes:
            raise ValueError(f"Slope limiter '{limiter}' not implemented")
        limiterFunction = slopeLimiterTypes[limiter]
    else:
        limiterFunction = None
    
    solution = convertConservativeToPrimitive(solution, gamma)
    
    leftState, rightState = reconstructionSchemes[method](solution, ghostCellCount, direction, limiterFunction)
    
    leftState = convertPrimitiveToConservative(leftState, gamma)
    rightState = convertPrimitiveToConservative(rightState, gamma)
    
    return leftState, rightState
