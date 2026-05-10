from functools import partial

from .residuals import computeResidual
from timeIntegrators import integrateSolution
from filtering import applyFilter


def updateSolution(timestep, solution, grid, solverConfig, testCaseConfig):
    timeIntegrator = solverConfig['timeIntegrator']
    ghostCellCount=grid.ghostCellCount

    residualFunction = partial(computeResidual, grid=grid, solverConfig=solverConfig, testCaseConfig=testCaseConfig)
    solution = integrateSolution(timeIntegrator, solution, timestep, residualFunction)
    
    # TODO: Try filtering only pressure, keep rho, u, v unfiltered
    # TODO: Try filtering with 6th order filter on pressure
    if solverConfig['filter']['type'] not in [None, 'None']:
        solution = applyFilter(solverConfig['filter'], solution, ghostCellCount)

    return solution