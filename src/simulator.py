import numpy as np
import time
from math import isnan

from meshing import UniformGrid2D
from meshing.ghostCellCounter import determineGhostCellsCount
from solver.timeStepCompute import computeTimeStep
from solver.updater import updateSolution

from fileHandling.databaseFiles import appendToH5Database, initializeH5Database

def runSimulation(solverConfig: dict, testCaseConfig: dict, fileIOConfig: dict):
    #! ------------------------------------------------------------- UNPACKING CONFIGURATIONS ------------------------------------------------------------
    cellCountX = solverConfig['cellCount']['x']
    cellCountY = solverConfig['cellCount']['y']

    cfl = solverConfig['CFL']

    saveInterval = solverConfig['saveInterval']
    print(f"Saving simulation data at every {saveInterval} iterations." if saveInterval != 0 else "Not saving intermediate simulation data, only final state will be saved.")
    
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
    physicalMask = grid.physicalCellMask

    #! Initialize the solution array and H5 database for storing results
    solution = np.zeros((4, grid.effectiveCellCountX, grid.effectiveCellCountY))

    fileName = initializeH5Database(solverConfig, testCaseConfig, fileIOConfig, grid)

    #! Apply and append initial conditions
    currentTime = timeFrame[0]
    iterationIdx = 0
    solution = initializer(grid.meshGrid, gamma, parameters)

    appendToH5Database(fileName, solution[:, *physicalMask], currentTime=currentTime, timeStep=0.0, computationTime=0.0)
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
        
        if saveInterval != 0:
            if iterationIdx % saveInterval == 0:
                appendToH5Database(fileName, solution[:, *physicalMask], currentTime, timeStep, computationTime)
                iterationsWrittenCount += 1
                lastIterationWritten = iterationIdx
    timeSteppingEndTime = time.perf_counter()
    
    if not isnan(timeStep):
        if not (lastIterationWritten == iterationIdx) or (saveInterval == 0):
            appendToH5Database(fileName, solution[:, *physicalMask], currentTime, timeStep, computationTime)
            iterationsWrittenCount += 1
            lastIterationWritten = iterationIdx
        finalValidTime = currentTime
        finalIterationWrittenCount = iterationsWrittenCount
        print(f"\nSimulation completed successfully. Final time reached: {currentTime:.4f} seconds.")
        runComplete = True
    else:
        print(f"\nTime step became NaN at iteration {iterationIdx}. Simulation terminated. Final valid time: {previousTime:.4f} seconds.")
        finalValidTime = previousTime
        finalIterationWrittenCount = previousIterationWrittenCount
        runComplete = False

    print(f"\nTime stepping loop duration: {timeSteppingEndTime - timeSteppingStartTime:.4f} seconds | Final time: {finalValidTime:.4f} seconds | Total iterations: {iterationIdx} | Total iterations saved: {finalIterationWrittenCount} | Run Complete: {'TRUE' if runComplete else 'FALSE'}")

    return runComplete, finalValidTime, finalIterationWrittenCount