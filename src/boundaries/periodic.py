# def periodicBoundary(face, solution, ghostCellCount, values):

#     ng = ghostCellCount

#     if face == 'left':
#         solution[:, :ng, :] = solution[:, -2*ng-ng:-ng, :]

#     elif face == 'right':
#         solution[:, -ng:, :] = solution[:, ng:2*ng, :]

#     elif face == 'bottom':
#         solution[:, :, :ng] = solution[:, :, -2*ng:-ng]

#     elif face == 'top':
#         solution[:, :, -ng:] = solution[:, :, ng:2*ng]

def periodicBoundary(face, solution, ghostCellCount, values):

    ng = ghostCellCount

    if face == "left":
        solution[:, :ng, :] = solution[:, -(2*ng):-ng, :]

    elif face == "right":
        solution[:, -ng:, :] = solution[:, ng:2*ng, :]

    elif face == "bottom":
        solution[:, :, :ng] = solution[:, :, -2*ng:-ng]

    elif face == "top":
        solution[:, :, -ng:] = solution[:, :, ng:2*ng]