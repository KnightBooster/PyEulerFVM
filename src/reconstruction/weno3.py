import numpy as np

def reconstructWENO3(solution, ghostCellCount, direction, limiterFunction=None):
    epsilon = 1e-12  # avoid division by zero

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
    # U_ip2 = slice(eng + 2, nX + eng + 1 + 2)
    
    U_jm1 = slice(eng - 1, nY + eng + 1 - 1)
    U_j = slice(eng, nY + eng + 1)
    U_jp1 = slice(eng + 1, nY + eng + 1 + 1)
    # U_jp2 = slice(eng + 2, nY + eng + 1 + 2)

    # ---------------------------------------------------------
    # X-DIRECTION RECONSTRUCTION
    # ---------------------------------------------------------
    if direction == 'x':

        # =====================================================
        # LEFT STATE at i+1/2
        # =====================================================

        u_im1 = solution[:, U_im1, realCells]
        u_i   = solution[:, U_i, realCells]
        u_ip1 = solution[:, U_ip1, realCells]

        # Candidate polynomials
        q0 = (-0.5 * u_im1) + (1.5 * u_i)
        q1 = (0.5 * u_i) + (0.5 * u_ip1)

        # Smoothness indicators
        beta0 = (u_i - u_im1)**2
        beta1 = (u_ip1 - u_i)**2

        # Linear weights
        d0 = 1.0 / 3.0
        d1 = 2.0 / 3.0

        # Nonlinear weights
        alpha0 = d0 / (epsilon + beta0)**2
        alpha1 = d1 / (epsilon + beta1)**2

        alphaSum = alpha0 + alpha1

        w0 = alpha0 / alphaSum
        w1 = alpha1 / alphaSum

        leftState = (w0 * q0) + (w1 * q1)

        # =====================================================
        # RIGHT STATE at i+1/2
        # =====================================================

        u_i   = solution[:, U_i, realCells]
        u_ip1 = solution[:, U_ip1, realCells]
        u_im1 = solution[:, U_im1, realCells]

        # Candidate polynomials
        q0 = (-0.5 * u_ip1) + (1.5 * u_i)
        q1 = (0.5 * u_i) + (0.5 * u_im1)

        # Smoothness indicators
        beta0 = (u_ip1 - u_i)**2
        beta1 = (u_i - u_im1)**2

        # Linear weights
        d0 = 1.0 / 3.0
        d1 = 2.0 / 3.0

        # Nonlinear weights
        alpha0 = d0 / (epsilon + beta0)**2
        alpha1 = d1 / (epsilon + beta1)**2

        alphaSum = alpha0 + alpha1

        w0 = alpha0 / alphaSum
        w1 = alpha1 / alphaSum

        rightState = (w0 * q0) + (w1 * q1)

    # ---------------------------------------------------------
    # Y-DIRECTION RECONSTRUCTION
    # ---------------------------------------------------------
    elif direction == 'y':

        # =====================================================
        # LEFT STATE at j+1/2
        # =====================================================

        u_jm1 = solution[:, realCells, U_jm1]
        u_j   = solution[:, realCells, U_j]
        u_jp1 = solution[:, realCells, U_jp1]

        q0 = (-0.5 * u_jm1) + (1.5 * u_j)
        q1 = (0.5 * u_j) + (0.5 * u_jp1)

        beta0 = (u_j - u_jm1)**2
        beta1 = (u_jp1 - u_j)**2

        d0 = 1.0 / 3.0
        d1 = 2.0 / 3.0

        alpha0 = d0 / (epsilon + beta0)**2
        alpha1 = d1 / (epsilon + beta1)**2

        alphaSum = alpha0 + alpha1

        w0 = alpha0 / alphaSum
        w1 = alpha1 / alphaSum

        leftState = (w0 * q0) + (w1 * q1)

        # =====================================================
        # RIGHT STATE at j+1/2
        # =====================================================

        u_j   = solution[:, realCells, U_j]
        u_jp1 = solution[:, realCells, U_jp1]
        u_jm1 = solution[:, realCells, U_jm1]

        q0 = (-0.5 * u_jp1) + (1.5 * u_j)
        q1 = (0.5 * u_j) + (0.5 * u_jm1)

        beta0 = (u_jp1 - u_j)**2
        beta1 = (u_j - u_jm1)**2

        d0 = 1.0 / 3.0
        d1 = 2.0 / 3.0

        alpha0 = d0 / (epsilon + beta0)**2
        alpha1 = d1 / (epsilon + beta1)**2

        alphaSum = alpha0 + alpha1

        w0 = alpha0 / alphaSum
        w1 = alpha1 / alphaSum

        rightState = (w0 * q0) + (w1 * q1)
        
    return leftState, rightState

