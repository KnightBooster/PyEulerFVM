def transmissiveBoundary(face, solution, ghostCellCount, values=None):

    ng = ghostCellCount

    if face == "left":
        solution[:, :ng, :] = solution[:, ng:ng+1, :]

    elif face == "right":
        solution[:, -ng:, :] = solution[:, -ng-1:-ng, :]

    elif face == "bottom":
        solution[:, :, :ng] = solution[:, :, ng:ng+1]

    elif face == "top":
        solution[:, :, -ng:] = solution[:, :, -ng-1:-ng]