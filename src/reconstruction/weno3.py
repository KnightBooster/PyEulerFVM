def reconstructWENO3(solution, ghostCellCount, direction, limiterFunction=None):
    ng = ghostCellCount
    eps = 1e-6

    if direction == 'x':
        U_im1 = solution[:, ng-1:-ng-1, ng:-ng]
        U_i   = solution[:, ng:-ng,     ng:-ng]
        U_ip1 = solution[:, ng+1:-ng+1, ng:-ng]
        U_ip2 = solution[:, ng+2:-ng+2, ng:-ng]

        # ----- LEFT STATE -----
        q0_L = 0.5 * (3*U_i - U_im1)
        q1_L = 0.5 * (U_i + U_ip1)

        beta0_L = (U_i - U_im1)**2
        beta1_L = (U_ip1 - U_i)**2

        d0, d1 = 1/3, 2/3

        alpha0 = d0 / (eps + beta0_L)**2
        alpha1 = d1 / (eps + beta1_L)**2

        w0 = alpha0 / (alpha0 + alpha1)
        w1 = alpha1 / (alpha0 + alpha1)

        leftState = w0 * q0_L + w1 * q1_L

        # ----- RIGHT STATE -----
        q0_R = 0.5 * (3*U_ip1 - U_ip2)
        q1_R = 0.5 * (U_i + U_ip1)

        beta0_R = (U_ip2 - U_ip1)**2
        beta1_R = (U_ip1 - U_i)**2

        alpha0 = d0 / (eps + beta0_R)**2
        alpha1 = d1 / (eps + beta1_R)**2

        w0 = alpha0 / (alpha0 + alpha1)
        w1 = alpha1 / (alpha0 + alpha1)

        rightState = w0 * q0_R + w1 * q1_R

    elif direction == 'y':
        U_jm1 = solution[:, ng:-ng, ng-1:-ng-1]
        U_j   = solution[:, ng:-ng, ng:-ng]
        U_jp1 = solution[:, ng:-ng, ng+1:-ng+1]
        U_jp2 = solution[:, ng:-ng, ng+2:-ng+2]

        # LEFT
        q0_L = 0.5 * (3*U_j - U_jm1)
        q1_L = 0.5 * (U_j + U_jp1)

        beta0_L = (U_j - U_jm1)**2
        beta1_L = (U_jp1 - U_j)**2

        d0, d1 = 1/3, 2/3

        alpha0 = d0 / (eps + beta0_L)**2
        alpha1 = d1 / (eps + beta1_L)**2

        w0 = alpha0 / (alpha0 + alpha1)
        w1 = alpha1 / (alpha0 + alpha1)

        leftState = w0 * q0_L + w1 * q1_L

        # RIGHT
        q0_R = 0.5 * (3*U_jp1 - U_jp2)
        q1_R = 0.5 * (U_j + U_jp1)

        beta0_R = (U_jp2 - U_jp1)**2
        beta1_R = (U_jp1 - U_j)**2

        alpha0 = d0 / (eps + beta0_R)**2
        alpha1 = d1 / (eps + beta1_R)**2

        w0 = alpha0 / (alpha0 + alpha1)
        w1 = alpha1 / (alpha0 + alpha1)

        rightState = w0 * q0_R + w1 * q1_R

    return leftState, rightState