import numpy as np

from boundaries import applyBoundaryConditions
from reconstruction import applyReconstruction
from numericalFlux import computeNumericalFlux
from physics.gravity import computeGravitySource

def computeFluxResidual(solution, grid, solverConfig, testCaseConfig):
    gamma = testCaseConfig['physicsConfig']['gamma']
    ng = grid.ghostCellCount
    
    # Apply boundary conditions to the solution
    solution = applyBoundaryConditions(
        boundaryConfiguration=testCaseConfig['boundary'],
        solution=solution, 
        ghostCellCount=grid.ghostCellCount
    )
    
    # Reconstruct states
    leftStateX, rightStateX, bottomStateY, topStateY = applyReconstruction(
        method=solverConfig['reconstructionMethod'],
        solution=solution,
        limiter=solverConfig['slopeLimiter'],
        gamma=gamma
    )
    
    # Expected shape of the reconstructed states:
    # leftStateX, rightStateX: (4, nx + 1, ny    )
    # bottomStateY, topStateY: (4, nx    , ny + 1)
    
    # Example:
    # For a grid with 100 physical cells in x and 100 physical cells in y, and 2 ghost cells:
    # Number of faces in x direction = 101, Number of faces in y direction = 101
    # So, leftStateX and rightStateX will have shape (4, 101, 100), and bottomStateY and topStateY will have shape (4, 100, 101)
    
    # print(f"Reconstructed states shapes:\n leftStateX: {leftStateX.shape}\n rightStateX: {rightStateX.shape}\n bottomStateY: {bottomStateY.shape}\n topStateY: {topStateY.shape}")
    # input("Press Enter to continue...")

    # Compute flux residuals using the numerical flux scheme
    fluxX = computeNumericalFlux(solverConfig['numericalFluxScheme'], leftStateX, rightStateX, direction='x', gamma=gamma)
    fluxY = computeNumericalFlux(solverConfig['numericalFluxScheme'], bottomStateY, topStateY, direction='y', gamma=gamma)
    
    fluxResidual = np.zeros_like(solution)

    fluxResidual[:, ng:-ng, ng:-ng] = (
        (fluxX[:,1:,:] - fluxX[:,:-1,:]) / grid.cellWidthX +
        (fluxY[:,:,1:] - fluxY[:,:,:-1]) / grid.cellWidthY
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

