# Reconstruction of the states using a linear polynomial curve fit to the cell-averaged values. This is a second-order spatial accurate method. The slope of the linear polynomial can be computed using the following three methods:
# 1. Central differencing
# 2. Forward differencing
# 3. Backward differencing

def reconstructLinearPolynomial(solution, limiterFunction=None):
    # Slope computation using central differencing
    slopeX  = (solution[:, 2:  , 2:-2] - solution[:,  :-2, 2:-2])
    slopeY  = (solution[:, 2:-2, 2:  ] - solution[:, 2:-2,  :-2])
    
    leftStateX   = solution[:, 1:-2, 2:-2] + (0.5 * slopeX[:,  :-1,  :  ])
    rightStateX  = solution[:, 2:-1, 2:-2] - (0.5 * slopeX[:, 1:  ,  :  ])

    # Bottom/Top states at Y-interfaces
    bottomStateY = solution[:, 2:-2, 1:-2] + (0.5 * slopeY[:,  :  ,  :-1])
    topStateY    = solution[:, 2:-2, 2:-1] - (0.5 * slopeY[:,  :  , 1:  ])

    return leftStateX, rightStateX, bottomStateY, topStateY