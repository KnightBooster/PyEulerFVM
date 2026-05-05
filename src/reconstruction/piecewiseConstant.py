def reconstructPiecewiseConstant(solution, ghostCellCount, direction, limiterFunction=None):
    ng = ghostCellCount

    U_i = slice(ng, -ng)
    U_ip1 = slice(ng + 1, -ng + 1)
    realCells = slice(ng, -ng)
    
    if direction == 'x':
        leftState  = solution[:, U_i, realCells]
        rightState = solution[:, U_ip1, realCells]
    elif direction == 'y':
        leftState  = solution[:, realCells, U_i]
        rightState = solution[:, realCells, U_ip1]
    
    return leftState, rightState