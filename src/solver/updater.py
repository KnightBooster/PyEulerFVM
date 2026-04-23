from functools import partial

from .residuals import computeResidual
from timeIntegrators import integrateSolution


def updateSolution(timeIntegrator, timestep, solution, grid, solverConfig, testCaseConfig):
    residualFunction = partial(computeResidual, grid=grid, solverConfig=solverConfig, testCaseConfig=testCaseConfig)
    
    solution = integrateSolution(timeIntegrator, solution, timestep, residualFunction)
    
    return solution