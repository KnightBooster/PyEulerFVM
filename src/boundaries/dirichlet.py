def dirichletBoundary(face, solution, ghostCellCount, values):

    g = ghostCellCount
    v = values[:, None, None]   # reshape for broadcasting

    if face == 'left':
        solution[:, :g, :] = v

    elif face == 'right':
        solution[:, -g:, :] = v

    elif face == 'bottom':
        solution[:, :, :g] = v

    elif face == 'top':
        solution[:, :, -g:] = v