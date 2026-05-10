import numpy as np
from physics.conversions import convertConservativeToPrimitive, convertPrimitiveToConservative

def filter_x(V, eps, ng):
    """
    Apply 3-point smoothing in x-direction.
    
    solution : solution array (nx, ny, nvar)
    eps : filter strength (0.01–0.05 recommended)
    ng  : number of ghost cells
    """
    V_new = V.copy()
    nX, _ = V.shape
    
    for i in range(ng, nX - ng):
        V_new[i, :] = V[i, :] + eps * (V[i+1, :] - 2.0*V[i, :] + V[i-1, :])
    
    return V_new


def filter_y(V, eps, ng):
    """
    Apply 3-point smoothing in y-direction.
    """
    V_new = V.copy()
    _, nY = V.shape
    
    for j in range(ng, nY - ng):
        V_new[:, j] = V[:, j] + eps * (V[:, j+1] - 2.0*V[:, j] + V[:, j-1])
    
    return V_new


def threePointSmoothingFilter(solution, ghostCellCount, variables):
    """
    Apply filtering in both directions (dimensionally split).
    """
    eps = 0.005
    variableIndices = {
        'rho': 0,
        'u': 1,
        'v': 2,
        'p': 3
    }
    # solution has shape (nVars, nx, ny) 
    primitiveSolution = convertConservativeToPrimitive(solution)
    for var in variables:
        if var in variableIndices:
            idx = variableIndices[var]
            primitiveSolution[idx, :, :] = filter_x(primitiveSolution[idx, :, :], eps, ghostCellCount)
            primitiveSolution[idx, :, :] = filter_y(primitiveSolution[idx, :, :], eps, ghostCellCount)
        else:
            raise ValueError(f"Unknown variable '{var}' for filtering.")
    return convertPrimitiveToConservative(primitiveSolution)


    

    # primitive = convertConservativeToPrimitive(solution)
    # primitive_filtered = filter_x(primitive, eps, ghostCellCount)
    # primitive_filtered = filter_y(primitive_filtered, eps, ghostCellCount)

    # # Keep the state physical after smoothing.
    # # primitive_filtered[0] = np.clip(primitive_filtered[0], 1e-8, None)
    # # primitive_filtered[-1] = np.clip(primitive_filtered[-1], 1e-8, None)

    # return convertPrimitiveToConservative(primitive_filtered)