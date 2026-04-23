def reconstructMUSCL(solution, limiterFunction=None):
    # 1. Compute Differences (Slopes)
    # Forward and Backward differences in X
    dfx_forward  = (solution[:, 2:  , 2:-2] - solution[:, 1:-1, 2:-2])
    dfx_backward = (solution[:, 1:-1, 2:-2] - solution[:,  :-2, 2:-2])

    # Forward and Backward differences in Y
    dfy_forward  = (solution[:, 2:-2, 2:  ] - solution[:, 2:-2, 1:-1])
    dfy_backward = (solution[:, 2:-2, 1:-1] - solution[:, 2:-2,  :-2])

    # 2. Apply Limiter to get slopes
    rX = dfx_backward / (dfx_forward + 1e-12)
    rY = dfy_backward / (dfy_forward + 1e-12)

    slopeX = limiterFunction(rX) * dfx_forward
    slopeY = limiterFunction(rY) * dfy_forward
    
    # 3. Reconstruct States at Faces
    # Left/Right states at X-interfaces
    # qL_i+1/2 = q_i + 0.5 * dx * slope_i
    # qR_i+1/2 = q_i+1 - 0.5 * dx * slope_i+1
    
    leftStateX   = solution[:, 1:-2, 2:-2] + 0.5 * slopeX[:,  :-1,  :  ]
    rightStateX  = solution[:, 2:-1, 2:-2] - 0.5 * slopeX[:, 1:  ,  :  ]

    # Bottom/Top states at Y-interfaces
    bottomStateY = solution[:, 2:-2, 1:-2] + 0.5 * slopeY[:,  :  ,  :-1]
    topStateY    = solution[:, 2:-2, 2:-1] - 0.5 * slopeY[:,  :  , 1:  ]

    return leftStateX, rightStateX, bottomStateY, topStateY