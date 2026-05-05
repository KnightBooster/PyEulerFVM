import numpy as np
from physics.conversions import convertConservativeToPrimitive

def computeJSTDissipation(solution, grid, gamma):
    ng = grid.ghostCellCount
    dx = grid.cellWidthX
    dy = grid.cellWidthY

    k2 = 0.5
    k4 = 0.02

    # --- Convert to primitive ---
    _, _, _, p = convertConservativeToPrimitive(solution, gamma)

    # --- Pressure sensor ---
    nu = np.zeros_like(p)

    nu[1:-1, 1:-1] = (
        np.abs(p[2:,1:-1] - 2*p[1:-1,1:-1] + p[:-2,1:-1]) + np.abs(p[1:-1,2:] - 2*p[1:-1,1:-1] + p[1:-1,:-2])
    ) / (
        np.abs(p[2:,1:-1] + 2*p[1:-1,1:-1] + p[:-2,1:-1]) + np.abs(p[1:-1,2:] + 2*p[1:-1,1:-1] + p[1:-1,:-2]) + 1e-6
    )

    # --- Initialize dissipation fluxes ---
    Dx = np.zeros_like(solution)
    Dy = np.zeros_like(solution)

    nx = solution.shape[1]
    ny = solution.shape[2]

    # =========================
    # X-direction dissipation
    # =========================
    for i in range(ng-1, nx-ng+1):
        eps2 = k2 * np.maximum(nu[i, :], nu[i+1, :])
        eps4 = np.maximum(0.0, k4 - eps2)

        Dx[:, i, :] = (
            eps2 * (solution[:, i+1, :] - solution[:, i, :])
            - eps4 * (solution[:, i+2, :] - 3*solution[:, i+1, :] + 3*solution[:, i, :] - solution[:, i-1, :])
        )

    # =========================
    # Y-direction dissipation
    # =========================
    for j in range(ng-1, ny-ng+1):
        eps2 = k2 * np.maximum(nu[:, j], nu[:, j+1])
        eps4 = np.maximum(0.0, k4 - eps2)

        Dy[:, :, j] = (
            eps2 * (solution[:, :, j+1] - solution[:, :, j])
            - eps4 * (solution[:, :, j+2] - 3*solution[:, :, j+1] + 3*solution[:, :, j] - solution[:, :, j-1])
        )

    # --- Convert dissipation flux to residual form ---
    dissipationResidual = np.zeros_like(solution)

    dissipationResidual[:, ng:-ng, ng:-ng] = -(
        (Dx[:, 1:-1, :] - Dx[:, :-2, :]) / dx +
        (Dy[:, :, 1:-1] - Dy[:, :, :-2]) / dy
    )

    return dissipationResidual