def reconstructPiecewiseConstant(solution, ghostCellCount, direction, limiterFunction=None):
    ng = ghostCellCount
    rng = 1
    eng = ng - rng
    
    _, eNx, eNy = solution.shape
    nX = eNx - 2*ng
    nY = eNy - 2*ng

    realCells = slice(ng, -ng)

    U_i = slice(eng, nX + eng + 1)
    U_ip1 = slice(eng + 1, nX + eng + 1 + 1)
    
    U_j = slice(eng, nY + eng + 1)
    U_jp1 = slice(eng + 1, nY + eng + 1 + 1)
    
    if direction == 'x':
        leftState  = solution[:, U_i, realCells]
        rightState = solution[:, U_ip1, realCells]
    elif direction == 'y':
        leftState  = solution[:, realCells, U_j]
        rightState = solution[:, realCells, U_jp1]
    
    return leftState, rightState