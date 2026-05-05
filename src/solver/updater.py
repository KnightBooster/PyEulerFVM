from functools import partial

from .residuals import computeResidual
from timeIntegrators import integrateSolution
from filtering import applyFilter


def updateSolution(timestep, solution, grid, solverConfig, testCaseConfig):
    timeIntegrator = solverConfig['timeIntegrator']
    ghostCellCount=grid.ghostCellCount

    residualFunction = partial(computeResidual, grid=grid, solverConfig=solverConfig, testCaseConfig=testCaseConfig)
    solution = integrateSolution(timeIntegrator, solution, timestep, residualFunction)
    
    if solverConfig['filterType'] not in [None, 'None']:
        solution = applyFilter(solverConfig['filterType'], solution, ghostCellCount)

    return solution