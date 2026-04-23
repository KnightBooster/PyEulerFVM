def reconstructFirstOrder(solution, limiterFunction=None):
    # ---------- X faces ----------
    leftStateX    = solution[:, :-1, 1:-1]
    rightStateX   = solution[:, 1:, 1:-1]

    # ---------- Y faces ----------
    bottomStateY  = solution[:, 1:-1, :-1]
    topStateY     = solution[:, 1:-1, 1:]

    return leftStateX, rightStateX, bottomStateY, topStateY