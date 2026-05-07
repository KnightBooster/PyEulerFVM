import numpy as np
import time
from math import isnan

from meshing import UniformGrid2D
from meshing.ghostCellCounter import determineGhostCellsCount
from solver.timeStepCompute import computeTimeStep
from solver.updater import updateSolution

from fileHandling.databaseFiles import appendToH5Database, initializeH5Database

def runSimulation(solverConfig: dict, testCaseConfig: dict):
    #! ------------------------------------------------------------- UNPACKING CONFIGURATIONS ------------------------------------------------------------
    cellCountX = solverConfig['cellCount']['x']
    cellCountY = solverConfig['cellCount']['y']

    cfl = solverConfig['CFL']

    saveInterval = solverConfig['saveInterval']
    
    # Unpacking test case configuration    
    initializer = testCaseConfig['initializer']
    timeFrame = testCaseConfig['timeFrame']
    physicsConfig = testCaseConfig['physicsConfig']
    domain = testCaseConfig['domain']
    parameters = testCaseConfig['parameters']
    
    gamma = physicsConfig['gamma']
    
    #! ------------------------------------------------------------- SOLVER EXECUTION STARTS HERE ------------------------------------------------------------
    
    #! Create the computational grid
    ghostCellCount = determineGhostCellsCount(solverConfig)
    grid = UniformGrid2D(domain, (cellCountX, cellCountY), ghostCellCount)

    #! Initialize the solution array and H5 database for storing results
    solution = np.zeros((4, grid.effectiveCellCountX, grid.effectiveCellCountY))

    fileName = initializeH5Database(solverConfig, testCaseConfig, grid)

    #! Apply and append initial conditions
    currentTime = timeFrame[0]
    iterationIdx = 0
    solution = initializer(grid.meshGrid, gamma, parameters)

    appendToH5Database(fileName, solution[:, *grid.physicalCellMask], currentTime=currentTime, timeStep=0.0, computationTime=0.0)
    iterationsWrittenCount = 1
    lastIterationWritten = 0

    #! TIME-MARCHING MAIN LOOP
    runComplete = False
    print("\tIteration\t|\tSolution Time\t\t|\tTime Step\t|\tComputation Time")
    timeSteppingStartTime = time.perf_counter()
    while currentTime < timeFrame[1]:
        timeStep = computeTimeStep(solution, (grid.cellWidthX, grid.cellWidthY), cfl, gamma)
        previousTime = currentTime
        currentTime += timeStep
        previousIterationWrittenCount = iterationsWrittenCount
        iterationIdx += 1

        iterationStartTime = time.perf_counter()
        solution = updateSolution(timeStep, solution, grid, solverConfig, testCaseConfig)
        iterationEndTime = time.perf_counter()

        computationTime = iterationEndTime - iterationStartTime
        
        print(f"\t{iterationIdx:04d}\t\t|\t{currentTime:.03f}\t\t\t|\t{timeStep:.07f}\t|\t{computationTime:.04f}\r", end="")
        
        if iterationIdx % saveInterval == 0:
            appendToH5Database(fileName, solution[:, *grid.physicalCellMask], currentTime, timeStep, computationTime)
            iterationsWrittenCount += 1
            lastIterationWritten = iterationIdx
    timeSteppingEndTime = time.perf_counter()
    
    #? Append final solution if it wasn't saved in the last iteration
    if not lastIterationWritten == iterationIdx:
        appendToH5Database(fileName, solution[:, *grid.physicalCellMask], currentTime, timeStep, computationTime)
        iterationsWrittenCount += 1
        lastIterationWritten = iterationIdx
    
    if isnan(timeStep):
        finalValidTime = previousTime
        finalTimeIdx = previousIterationWrittenCount - 1
        print(f"\nTime step became NaN at iteration {iterationIdx}. Simulation terminated. Final valid time: {finalValidTime:.4f} seconds.")
        runComplete = False
    elif currentTime >= timeFrame[1]:
        finalValidTime = currentTime
        finalTimeIdx = iterationsWrittenCount - 1
        print(f"\nSimulation completed successfully. Final time reached: {currentTime:.4f} seconds.")
        runComplete = True
    else:
        finalValidTime = currentTime
        finalTimeIdx = iterationsWrittenCount - 1
        print(f"\nSimulation stopped at iteration {iterationIdx}. Final time: {currentTime:.4f} seconds.")
        runComplete = False

    print(f"\nTime stepping loop duration: {timeSteppingEndTime - timeSteppingStartTime:.4f} seconds | Final time: {currentTime:.4f} seconds | Total iterations: {iterationIdx} | Total iterations saved: {iterationsWrittenCount}")

    return runComplete, finalValidTime, finalTimeIdx