def reconstructQuadraticPolynomial(solution, ghostCellCount, direction, limiterFunction=None):
    ng = ghostCellCount

    if direction == 'x':
        U_im1 = solution[:, ng-1:-ng-1, ng:-ng]
        U_i   = solution[:, ng:-ng,     ng:-ng]
        U_ip1 = solution[:, ng+1:-ng+1, ng:-ng]
        U_ip2 = solution[:, ng+2:-ng+2, ng:-ng]

        # Left state at i+1/2 (from cell i)
        leftState = (-U_im1 + 5*U_i + 2*U_ip1) / 6.0

        # Right state at i+1/2 (from cell i+1)
        rightState = (2*U_i + 5*U_ip1 - U_ip2) / 6.0

    elif direction == 'y':
        U_jm1 = solution[:, ng:-ng, ng-1:-ng-1]
        U_j   = solution[:, ng:-ng, ng:-ng]
        U_jp1 = solution[:, ng:-ng, ng+1:-ng+1]
        U_jp2 = solution[:, ng:-ng, ng+2:-ng+2]

        leftState = (-U_jm1 + 5*U_j + 2*U_jp1) / 6.0
        rightState = (2*U_j + 5*U_jp1 - U_jp2) / 6.0

    return leftState, rightState