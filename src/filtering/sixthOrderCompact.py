import numpy as np

# -------------------------------
# Tridiagonal Solver (Thomas)
# -------------------------------
def solve_tridiagonal(a, b, c, d):
    n = len(d)

    c_star = np.zeros(n)
    d_star = np.zeros(n)

    c_star[0] = c[0] / b[0]
    d_star[0] = d[0] / b[0]

    for i in range(1, n):
        denom = b[i] - a[i] * c_star[i-1]
        c_star[i] = c[i] / denom if i < n-1 else 0.0
        d_star[i] = (d[i] - a[i] * d_star[i-1]) / denom

    x = np.zeros(n)
    x[-1] = d_star[-1]

    for i in reversed(range(n-1)):
        x[i] = d_star[i] - c_star[i] * x[i+1]

    return x


# -------------------------------
# 1D Compact Filter (Corrected)
# -------------------------------
def apply_compact_filter_1D(u, start, end):
    alpha = 0.49

    a0 = 11/16 + (5/8)*alpha
    a1 = 15/32 + (17/16)*alpha
    a2 = -3/16 + (3/8)*alpha
    N = len(u)

    rhs = u.copy()

    # Valid stencil region
    i_start = start + 2
    i_end   = end - 2

    # ---- interior stencil ----
    for i in range(i_start, i_end):
        rhs[i] = (
            a0*u[i]
            + a1*(u[i+1] + u[i-1])
            + a2*(u[i+2] + u[i-2])
        )

    # ---- Build tridiagonal system ONLY for valid region ----
    size = i_end - i_start

    a = np.full(size, alpha)
    b = np.ones(size)
    c = np.full(size, alpha)

    # RHS slice
    rhs_local = rhs[i_start:i_end]

    # Solve
    u_hat_local = solve_tridiagonal(a, b, c, rhs_local)

    # Insert back
    u_hat = u.copy()
    u_hat[i_start:i_end] = u_hat_local

    return u_hat


# -------------------------------
# X-direction filtering
# -------------------------------
def filter_x(u, ng):
    nx, ny = u.shape
    u_hat = u.copy()

    for j in range(ng, ny-ng):
        row = u[:, j]

        filtered_row = apply_compact_filter_1D(
            row,
            start=ng,
            end=nx-ng
        )

        u_hat[:, j] = filtered_row

    return u_hat


# -------------------------------
# Y-direction filtering
# -------------------------------
def filter_y(u, ng):
    nx, ny = u.shape
    u_hat = u.copy()

    for i in range(ng, nx-ng):
        col = u[i, :]

        filtered_col = apply_compact_filter_1D(
            col,
            start=ng,
            end=ny-ng
        )

        u_hat[i, :] = filtered_col

    return u_hat


# -------------------------------
# 2D Filter (dimension splitting)
# -------------------------------
def filter_2D(u, ng):
    u = filter_x(u, ng)
    u = filter_y(u, ng)
    return u


# -------------------------------
# Apply to conserved variables
# -------------------------------
def sixthOrderCompactFilter(solution, ghostCellCount):
    """
    solution shape: (4, Nx, Ny)
    variables: [rho, rho_u, rho_v, rho_E]
    """

    U_filtered = solution.copy()

    for var in range(4):
        U_filtered[var] = filter_2D(
            solution[var],
            ghostCellCount
        )

    return U_filtered