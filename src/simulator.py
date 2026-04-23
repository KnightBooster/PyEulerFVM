from typing import Literal
import numpy as np
import time

from meshing import UniformGrid2D
from reconstruction import determineGhostCellsCount
from testCases import importTestCaseConfig
from solver.timeStepCompute import computeTimeStep
from solver.updater import updateSolution

from fileHandling.dataSaver import appendToH5Database, initializeH5Database
from fileHandling.fileFinder import findFileFromConfig

def runSimulation(solverConfig: dict) -> Literal['NotExecuted'] | Literal['SimulationCompleted']:
    SIMSTATUS = 'NotExecuted'
    
    # Unpack configuration parameters
    testCaseName = solverConfig['testCaseName']
    
    numericalFluxScheme = solverConfig['numericalFluxScheme']
    reconstructionMethod = solverConfig['reconstructionMethod']
    slopeLimiter = solverConfig['slopeLimiter']
    
    cellCountX = solverConfig['cellCountX']
    cellCountY = solverConfig['cellCountY']
    
    cfl = solverConfig['CFL']
    timeIntegrator = solverConfig['timeIntegrator']
    
    saveData = solverConfig['saveData']
    saveInterval = solverConfig['saveInterval']
    
    # Unpacking test case configuration
    testCaseConfig = importTestCaseConfig(testCaseName)
    
    initializer = testCaseConfig['initializer']
    timeFrame = testCaseConfig['timeFrame']
    boundaryConfig = testCaseConfig['boundary']
    physicsConfig = testCaseConfig['physicsConfig']
    domain = testCaseConfig['domain']
    parameters = testCaseConfig['parameters']
    
    gamma = physicsConfig['gamma']
    
    # ----------------------------------------------------------------------------------------------------------------------------------------------------------------
    
    if not saveData:
        input("Data saving is disabled. Press Enter to confirm and continue without saving data...")
    
    # -----------------------------------------------------------------------------------------------------------------------------------------------------------------

    # Create the computational grid
    ghostCellCount = determineGhostCellsCount(reconstructionMethod)
    grid = UniformGrid2D(domain, (cellCountX, cellCountY), ghostCellCount)

    # Initialize the solution array
    solution = np.zeros((4, grid.effectiveCellCountX, grid.effectiveCellCountY))

    # Data file initialization
    if saveData:
        _, fileName, fileExists = findFileFromConfig(solverConfig, 'solutionData')
        if fileExists:
            return 'NotExecuted'

        initializeH5Database(fileName, solverConfig, testCaseConfig, grid)


    # Setup Time Parameters
    currentTime = timeFrame[0]
    iterationCount = 0

    # Apply initial conditions
    solution = initializer(grid.meshGrid, gamma, parameters)

    if saveData:
        appendToH5Database(fileName, solution[:, *grid.physicalCellMask], currentTime=0.0, timeStep=0.0, computationTime=0.0)
        iterationsWrittenCount = 1
        lastIterationWritten = 0

    print("\tIteration\t|\tSolution Time\t\t|\tTime Step\t|\tComputation Time")
    timeSteppingStartTime = time.perf_counter()
    while currentTime < timeFrame[1]:
        timeStep = computeTimeStep(solution, (grid.cellWidthX, grid.cellWidthY), cfl, gamma)
        currentTime += timeStep
        iterationCount += 1

        iterationStartTime = time.perf_counter()
        solution = updateSolution(timeIntegrator, timeStep, solution, grid, solverConfig, testCaseConfig)
        iterationEndTime = time.perf_counter()

        computationTime = iterationEndTime - iterationStartTime
        
        print(f"\t{iterationCount:04d}\t\t|\t{currentTime:.03f}\t\t\t|\t{timeStep:.07f}\t|\t{computationTime:.04f}\r", end="")
        if saveData:
            if iterationCount % saveInterval == 0:
                appendToH5Database(fileName, solution[:, *grid.physicalCellMask], currentTime, timeStep, computationTime)
                iterationsWrittenCount += 1
                lastIterationWritten = iterationCount
    timeSteppingEndTime = time.perf_counter()

    # Append final solution if it wasn't saved in the last iteration
    if not lastIterationWritten == iterationCount:
        appendToH5Database(fileName, solution[:, *grid.physicalCellMask], currentTime, timeStep, computationTime)

    SIMSTATUS = 'SimulationCompleted'
    print(f"\nTime stepping loop duration: {timeSteppingEndTime - timeSteppingStartTime:.4f} seconds | Final time: {currentTime:.4f} seconds | Total iterations: {iterationCount}", end="")
    if saveData:
        print(f" | Total iterations saved: {iterationsWrittenCount}")
    else:
        print()
        
    return SIMSTATUS

if __name__ == "__main__":
    # testCaseName = 'ShuOsher'
    # numericalFluxSchemes = ['Rusanov', 'KEP', 'KEEP']
    # reconstructionMethods = ['FirstOrder', 'MUSCL']
    # cellCounts = ((128, 1), (256, 1), (512, 1), (1024, 1), (2048, 1))
    
    # for cellCountX, cellCountY in cellCounts:    
    #     for numericalFluxScheme in numericalFluxSchemes:
    #         for reconstructionMethod in reconstructionMethods:
    #             if reconstructionMethod == 'FirstOrder':
    #                 slopeLimiter = None
    #                 runSimulation(testCaseName, numericalFluxScheme, reconstructionMethod, slopeLimiter, cellCountX, cellCountY)
    #             else:
    #                 for slopeLimiter in ['vanAlbada']:
    #                     runSimulation(testCaseName, numericalFluxScheme, reconstructionMethod, slopeLimiter, cellCountX, cellCountY)
    
    # Available test cases:
    # 1. Sod's Shock Tube [SodShockTube]
    # 2. Shu-Osher Density-Shock Waves Interaction [ShuOsher]
    # 3. Taylor-Green Vortex [TGVortex1 for Mach 0.05 and TGVortex2 for Mach 0.4]
    # 4. Kelvin-Helmholtz Instability [KHInstability]
    # 5. Rayleigh-Taylor Instability [RTInstability]
    # 6. Uniform Flow [UniformFlow]
    # 7. Uniform Advection [UniformAdvection]
    
    testCaseName = 'RTInstability'
    numericalFluxScheme = 'Rusanov'
    reconstructionMethod = 'MUSCL'
    slopeLimiter = None
    cellCountX, cellCountY = 64, 256
    runSimulation(testCaseName, numericalFluxScheme, reconstructionMethod, slopeLimiter, cellCountX, cellCountY)