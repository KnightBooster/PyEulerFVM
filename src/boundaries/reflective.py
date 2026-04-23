def reflectiveBoundary(face, solution, ghostCellCount, values=None):
    ng = ghostCellCount
    
    if face == "left":
        solution[:, :ng, :] = solution[:, ng:2*ng, :][:, ::-1, :]
        solution[1, :ng, :] *= -1   # flip x-momentum

    elif face == "right":
        solution[:, -ng:, :] = solution[:, -2*ng:-ng, :][:, ::-1, :]
        solution[1, -ng:, :] *= -1

    elif face == "bottom":
        solution[:, :, :ng] = solution[:, :, ng:2*ng][:, :, ::-1]
        solution[2, :, :ng] *= -1   # flip y-momentum

    elif face == "top":
        solution[:, :, -ng:] = solution[:, :, -2*ng:-ng][:, :, ::-1]
        solution[2, :, -ng:] *= -1