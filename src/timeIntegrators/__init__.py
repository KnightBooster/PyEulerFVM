from .forwardEuler import applyforwardEuler
from .SSPRK3 import applySSPRK3
from .RK4 import applyRK4

integrationSchemes = {
    'ForwardEuler': applyforwardEuler,
    'SSPRK3': applySSPRK3,
    'RK4': applyRK4
}

def integrateSolution(scheme, solution, timeStep, residualFunction, filterFunction):
    if scheme in integrationSchemes:
        return integrationSchemes[scheme](solution, timeStep, residualFunction, filterFunction)
    else:
        raise ValueError(
            f"Time integration scheme '{scheme}' is not recognized. "
            "Available schemes: 'ForwardEuler', 'SSPRK3'."
        )
