import numpy as np

def reconstructLinearPolynomial(solution, ghostCellCount, direction, limiterFunction=None):
    ng = ghostCellCount
    eps = 1e-12  # avoid division by zero

    if direction == 'x':
        # ----- Slopes at i -----
        dU_minus = solution[:, ng-1:-ng-1, ng:-ng] - solution[:, ng-2:-ng-2, ng:-ng]
        dU_plus  = solution[:, ng:-ng  , ng:-ng]   - solution[:, ng-1:-ng-1, ng:-ng]

        if limiterFunction is None:
            slope_i = 0.5 * (dU_minus + dU_plus)   # central difference
        else:
            r_i = dU_minus / (dU_plus + eps)
            phi_i = limiterFunction(r_i)
            slope_i = phi_i * dU_plus

        # ----- Slopes at i+1 -----
        dU_minus_p1 = solution[:, ng:-ng, ng:-ng]     - solution[:, ng-1:-ng-1, ng:-ng]
        dU_plus_p1  = solution[:, ng+1:-ng+1, ng:-ng] - solution[:, ng:-ng,     ng:-ng]

        if limiterFunction is None:
            slope_ip1 = 0.5 * (dU_minus_p1 + dU_plus_p1)
        else:
            r_ip1 = dU_minus_p1 / (dU_plus_p1 + eps)
            phi_ip1 = limiterFunction(r_ip1)
            slope_ip1 = phi_ip1 * dU_plus_p1

        # ----- Reconstruction -----
        leftState  = solution[:, ng-1:-ng, ng:-ng] + 0.5 * slope_i
        rightState = solution[:, ng:-ng+1, ng:-ng] - 0.5 * slope_ip1

    elif direction == 'y':
        dU_minus = solution[:, ng:-ng, ng-1:-ng-1] - solution[:, ng:-ng, ng-2:-ng-2]
        dU_plus  = solution[:, ng:-ng, ng:-ng]     - solution[:, ng:-ng, ng-1:-ng-1]

        if limiterFunction is None:
            slope_j = 0.5 * (dU_minus + dU_plus)
        else:
            r_j = dU_minus / (dU_plus + eps)
            phi_j = limiterFunction(r_j)
            slope_j = phi_j * dU_plus

        dU_minus_p1 = solution[:, ng:-ng, ng:-ng]     - solution[:, ng:-ng, ng-1:-ng-1]
        dU_plus_p1  = solution[:, ng:-ng, ng+1:-ng+1] - solution[:, ng:-ng, ng:-ng]

        if limiterFunction is None:
            slope_jp1 = 0.5 * (dU_minus_p1 + dU_plus_p1)
        else:
            r_jp1 = dU_minus_p1 / (dU_plus_p1 + eps)
            phi_jp1 = limiterFunction(r_jp1)
            slope_jp1 = phi_jp1 * dU_plus_p1

        leftState  = solution[:, ng:-ng, ng-1:-ng] + 0.5 * slope_j
        rightState = solution[:, ng:-ng, ng:-ng+1] - 0.5 * slope_jp1

    return leftState, rightState