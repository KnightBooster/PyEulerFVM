import numpy as np

from boundaries import applyBoundaryConditions
from numericalFlux import computeNumericalFlux
from physics.gravity import computeGravitySource
from dissipationModels import computeDissipation

def computeFluxResidual(solution, grid, solverConfig, testCaseConfig):
    gamma = testCaseConfig['physicsConfig']['gamma']
    ng = grid.ghostCellCount

    # Apply boundary conditions to the solution
    solution = applyBoundaryConditions(
        boundaryConfig=testCaseConfig['boundary'],
        solution=solution, 
        ghostCellCount=grid.ghostCellCount
    )
    
    # Compute flux residuals using the numerical flux scheme
    fluxX = computeNumericalFlux(solverConfig, solution, direction='x', ghostCellCount=grid.ghostCellCount, gamma=gamma)
    fluxY = computeNumericalFlux(solverConfig, solution, direction='y', ghostCellCount=grid.ghostCellCount, gamma=gamma)
    
    fluxResidual = np.zeros_like(solution)
    fluxResidual[:, ng:-ng, ng:-ng] = (
        (fluxX[:, 1: ,  : ] - fluxX[:, :-1, :  ]) / grid.cellWidthX +
        (fluxY[:,  : , 1: ] - fluxY[:, :  , :-1]) / grid.cellWidthY
    )
    
    return fluxResidual

def computeSourceResidual(solution, testCaseConfig):
    gravity = testCaseConfig['physicsConfig']['gravity']
    sourceResidual = computeGravitySource(solution, gravity)
    return sourceResidual

def computeResidual(solution, grid, solverConfig, testCaseConfig):
    fluxResidual = computeFluxResidual(solution, grid, solverConfig, testCaseConfig)
    sourceResidual = computeSourceResidual(solution, testCaseConfig)
    
    residual = fluxResidual - sourceResidual
    
    return residual