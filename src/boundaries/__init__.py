from .periodic import periodicBoundary
from .transmissive import transmissiveBoundary
from .dirichlet import dirichletBoundary
from .reflective import reflectiveBoundary

# Skeleton of a boundary configuration dictionary
# boundaryConfiguration = {
#     'left': {
#         'type': 'periodic',
#         'value': None
#         },
#     'right': {
#         'type': 'periodic',
#         'value': None
#         },
#     'bottom': {
#         'type': 'dirichlet',
#         'value': np.array([1.0, 0.0, 0.0, 1.0])  # Example: [rho, rho*u, rho*v, rho*E]
#         },
#     'top': {
#         'type': 'dirichlet',
#         'value': np.array([0.125, 0.0, 0.0, 0.1])  # Example: [rho, rho*u, rho*v, rho*E]
#         }
# }
# Note: The 'value' field will always contain the conservative variables, not the primitive variables. The conversion from primitive to conservative variables should be handled prior to applying the boundary conditions.

boundaries = {
    'periodic': periodicBoundary,
    'transmissive': transmissiveBoundary,
    'dirichlet': dirichletBoundary,
    'reflective': reflectiveBoundary
}

def applyBoundaryConditions(boundaryConfiguration, solution, ghostCellCount):

    for face, config in boundaryConfiguration.items():

        boundaryType = config['type']
        values = config.get('value')

        if boundaryType not in boundaries:
            raise ValueError(f"Unknown boundary condition: {boundaryType}")

        boundaries[boundaryType](face, solution, ghostCellCount, values)

    return solution