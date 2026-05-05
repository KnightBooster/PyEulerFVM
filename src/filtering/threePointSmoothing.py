import numpy as np
from physics.conversions import convertConservativeToPrimitive, convertPrimitiveToConservative

def filter_x(u, eps, ng):
    """
    Apply 3-point smoothing in x-direction.
    
    u   : solution array (nx, ny, nvar)
    eps : filter strength (0.01–0.05 recommended)
    ng  : number of ghost cells
    """
    u_new = u.copy()
    
    nx, ny, nvar = u.shape
    
    for i in range(ng, nx - ng):
        u_new[i, :, :] = u[i, :, :] + eps * (
            u[i+1, :, :] - 2.0*u[i, :, :] + u[i-1, :, :]
        )
    
    return u_new


def filter_y(u, eps, ng):
    """
    Apply 3-point smoothing in y-direction.
    """
    u_new = u.copy()
    
    nx, ny, nvar = u.shape
    
    for j in range(ng, ny - ng):
        u_new[:, j, :] = u[:, j, :] + eps * (
            u[:, j+1, :] - 2.0*u[:, j, :] + u[:, j-1, :]
        )
    
    return u_new


def threePointSmoothingFilter(solution, ghostCellCount):
    """
    Apply filtering in both directions (dimensionally split).
    """
    eps = 0.005

    primitive = convertConservativeToPrimitive(solution)
    primitive_filtered = filter_x(primitive, eps, ghostCellCount)
    primitive_filtered = filter_y(primitive_filtered, eps, ghostCellCount)

    # Keep the state physical after smoothing.
    # primitive_filtered[0] = np.clip(primitive_filtered[0], 1e-8, None)
    # primitive_filtered[-1] = np.clip(primitive_filtered[-1], 1e-8, None)

    return convertPrimitiveToConservative(primitive_filtered)