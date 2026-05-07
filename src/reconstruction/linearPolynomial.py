import numpy as np

def reconstructLinearPolynomial(solution, ghostCellCount, direction, limiterFunction=None):
    eps = 1e-12  # avoid division by zero

    ng = ghostCellCount
    rng = 1
    eng = ng - rng
    
    _, eNx, eNy = solution.shape
    nX = eNx - 2*ng
    nY = eNy - 2*ng

    realCells = slice(ng, -ng)

    U_im1 = slice(eng - 1, nX + eng + 1 - 1)
    U_i = slice(eng, nX + eng + 1)
    U_ip1 = slice(eng + 1, nX + eng + 1 + 1)
    U_ip2 = slice(eng + 2, nX + eng + 1 + 2)
    
    U_jm1 = slice(eng - 1, nY + eng + 1 - 1)
    U_j = slice(eng, nY + eng + 1)
    U_jp1 = slice(eng + 1, nY + eng + 1 + 1)
    U_jp2 = slice(eng + 2, nY + eng + 1 + 2)
    
    if direction == 'x':
        # ----- Slopes at i -----
        dU_minus = solution[:, U_i, realCells] - solution[:, U_im1, realCells]
        dU_plus  = solution[:, U_ip1, realCells]   - solution[:, U_i, realCells]

        if limiterFunction is None:
            slope_i = 0.5 * (dU_minus + dU_plus)   # central difference
        else:
            r_i = dU_minus / (dU_plus + eps)
            phi_i = limiterFunction(r_i)
            slope_i = phi_i * dU_plus

        # ----- Slopes at i+1 -----
        dU_minus_p1 = solution[:, U_ip1, realCells] - solution[:, U_i, realCells]
        dU_plus_p1  = solution[:, U_ip2, realCells] - solution[:, U_ip1, realCells]

        if limiterFunction is None:
            slope_ip1 = 0.5 * (dU_minus_p1 + dU_plus_p1)
        else:
            r_ip1 = dU_minus_p1 / (dU_plus_p1 + eps)
            phi_ip1 = limiterFunction(r_ip1)
            slope_ip1 = phi_ip1 * dU_plus_p1

        # ----- Reconstruction -----
        leftState  = solution[:, U_i, realCells] + 0.5 * slope_i
        rightState = solution[:, U_ip1, realCells] - 0.5 * slope_ip1

    elif direction == 'y':
        dU_minus = solution[:, realCells, U_j]   - solution[:, realCells, U_jm1]
        dU_plus  = solution[:, realCells, U_jp1] - solution[:, realCells, U_j]

        if limiterFunction is None:
            slope_j = 0.5 * (dU_minus + dU_plus)
        else:
            r_j = dU_minus / (dU_plus + eps)
            phi_j = limiterFunction(r_j)
            slope_j = phi_j * dU_plus

        dU_minus_p1 = solution[:, realCells, U_jp1] - solution[:, realCells, U_j]
        dU_plus_p1  = solution[:, realCells, U_jp2] - solution[:, realCells, U_jp1]

        if limiterFunction is None:
            slope_jp1 = 0.5 * (dU_minus_p1 + dU_plus_p1)
        else:
            r_jp1 = dU_minus_p1 / (dU_plus_p1 + eps)
            phi_jp1 = limiterFunction(r_jp1)
            slope_jp1 = phi_jp1 * dU_plus_p1

        leftState  = solution[:, realCells, U_j] + 0.5 * slope_j
        rightState = solution[:, realCells, U_jp1] - 0.5 * slope_jp1

    return leftState, rightState