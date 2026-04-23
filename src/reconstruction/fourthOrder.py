def reconstructFourthOrder(solution, limiterFunction=None):
# ---------- X faces ----------
    U_im1 = solution[:, :-3, 2:-2]
    U_i   = solution[:, 1:-2, 2:-2]
    U_ip1 = solution[:, 2:-1, 2:-2]
    U_ip2 = solution[:, 3:, 2:-2]

    faceStateX = (
        (-1/16) * U_im1 +
        ( 9/16) * U_i +
        ( 9/16) * U_ip1 +
        (-1/16) * U_ip2
    )

    leftStateX  = faceStateX
    rightStateX = faceStateX


    # ---------- Y faces ----------
    U_jm1 = solution[:, 2:-2, :-3]
    U_j   = solution[:, 2:-2, 1:-2]
    U_jp1 = solution[:, 2:-2, 2:-1]
    U_jp2 = solution[:, 2:-2, 3:]

    faceStateY = (
        (-1/16) * U_jm1 +
        ( 9/16) * U_j +
        ( 9/16) * U_jp1 +
        (-1/16) * U_jp2
    )

    bottomStateY = faceStateY
    topStateY    = faceStateY

    return leftStateX, rightStateX, bottomStateY, topStateY