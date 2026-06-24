import os
from numericalFlux import fluxSchemes

def findFileFromConfig(solverConfig, fileIOConfig, fileType):
    fileNames = {
        'solutionData': 'solution.h5',
        'visualization': 'None',
        'solverLog': 'simulation.log'
    }
        
    testCaseName = solverConfig['testCaseName']
    
    numericalFluxScheme = solverConfig['numericalFluxScheme']
    reconstructionMethod = solverConfig['reconstructionMethod']
    slopeLimiter = solverConfig['slopeLimiter']
    
    dissipationModel = solverConfig['dissipation']['model']
    dissipationFactor = solverConfig['dissipation']['factor'] 
    
    cellCountX = solverConfig['cellCount']['x']
    cellCountY = solverConfig['cellCount']['y']
    
    CFL = solverConfig['CFL']
    timeIntegrator = solverConfig['timeIntegrator']
    
    filterType = solverConfig['filter']['type']
    filterFactor = solverConfig['filter']['factor']
    filterVariables = solverConfig['filter']['variables']
    filterWhenToApply = solverConfig['filter']['whenToApply']
    
    # --------------------------------------------------------------------------------------------------------------------
    
    # 1. Construct the directory path based on the configuration parameters and create it if it doesn't exist
    directoryPath = ''
    
    # a. Level 1: Based on file type (solution data, visualization, logs)
    fileDirectories = {
        'solutionData': fileIOConfig['dataDirectory'],
        'visualization': fileIOConfig['visualizationDirectory'],
        'solverLog': fileIOConfig['logDirectory']
    }
    directoryPath += f'{fileDirectories[fileType]}/'
    
    # b. Level 2: Based on test case name (e.g., TGVortex, ShockTube, etc.)
    if testCaseName == 'TGVortex':
        testCaseConfig = solverConfig['testCaseConfig']
        machNumber = testCaseConfig['parameters']['initialMachNumber']
        directoryPath += f'{testCaseName}/Mach{machNumber}/'
    else:
        directoryPath += f'{testCaseName}/'
        
    # c. Level 3: Based on numerical flux scheme
    if fluxSchemes[numericalFluxScheme]['type'] == 'Interface':
        if slopeLimiter not in [None, 'None'] and reconstructionMethod in ['LinearPolynomial', 'MUSCL']:
            directoryPath += f'{numericalFluxScheme}/{reconstructionMethod}_{slopeLimiter}/'
        else:
            directoryPath += f'{numericalFluxScheme}/{reconstructionMethod}/'
    else:
        directoryPath += f'{numericalFluxScheme}/'
    
    # d. Level 4: Based on dissipation model and factor
    if dissipationModel not in [None, 'None']:
        directoryPath += f'{dissipationFactor}x{dissipationModel}/'
    else:
        directoryPath += f'noAddedDissipation/'
    
    # e. Level 5: Based on filtering
    vars = ''.join([var[0] for var in filterVariables])  # e.g., 'p' for pressure only, 'ruvp' for all variables
    if filterType not in [None, 'None']:
        directoryPath += f'filtered_{vars}_{filterFactor:.1f}x{filterType}/'
        if filterWhenToApply == 'afterEachRKStage':
            directoryPath += f'afterEachRKStage/'
        elif filterWhenToApply == 'afterAllRKStages':
            directoryPath += f'afterAllRKStages/'
    else:
        directoryPath += f'unfiltered/'

    # f. Level 6: Based on time integrator, CFL number, and cell count
    directoryPath += f'{timeIntegrator}/CFL{CFL}/{cellCountX}x{cellCountY}cells/'
    
    os.makedirs(directoryPath, exist_ok=True)
    
    # 2. Construct the full file path
    filePath = os.path.join(directoryPath, fileNames[fileType])
    
    # 3. Check if the file already exists
    if not os.path.exists(filePath):
        fileExists = False
    else:
        fileExists = True
        
    return directoryPath, filePath, fileExists