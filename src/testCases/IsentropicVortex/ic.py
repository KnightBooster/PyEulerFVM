import numpy as np

def initIsentropicVortex(meshGrid, gamma=1.4, parameters=None):
    X = meshGrid[0]
    Y = meshGrid[1]
    
    freestreamU = parameters['freestreamU']
    freestreamV = parameters['freestreamV']
    freestreamT = parameters['freestreamT']

    # --- Vortex parameters ---
    vortexStrength = parameters['vortexStrength']
    x0 = parameters['x0']
    y0 = parameters['y0']

    # --- Compute radius squared ---
    r2 = (X - x0)**2 + (Y - y0)**2

    # --- Velocity perturbation ---
    factor = vortexStrength / (2 * np.pi) * np.exp(0.5 * (1 - r2))

    du = -factor * (Y - y0)
    dv =  factor * (X - x0)

    # --- Temperature perturbation ---
    dT = -((gamma - 1) * vortexStrength**2) / (8 * gamma * np.pi**2) * np.exp(1 - r2)

    # --- Primitive variables ---
    u = freestreamU + du
    v = freestreamV + dv
    T = freestreamT + dT

    rho = T ** (1 / (gamma - 1))
    p = rho ** gamma

    # --- Conservative variables ---
    rhou = rho * u
    rhov = rho * v
    rhoE = (p / (gamma - 1)) + (0.5 * rho * (u**2 + v**2))

    # --- Pack solution ---
    solution = np.zeros((4, X.shape[0], X.shape[1]))

    solution[0] = rho
    solution[1] = rhou
    solution[2] = rhov
    solution[3] = rhoE

    return solution