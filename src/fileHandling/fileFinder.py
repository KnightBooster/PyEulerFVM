import os
from numericalFlux import fluxSchemes

def findFileFromConfig(config, fileType):
    fileNames = {
        'solutionData': 'solution.h5',
        'visualization': 'None',
        'solverLog': 'simulation.log'
    }
        
    testCaseName = config['testCaseName']
    
    numericalFluxScheme = config['numericalFluxScheme']
    reconstructionMethod = config['reconstructionMethod']
    slopeLimiter = config['slopeLimiter']
    
    dissipationModel = config['dissipation']['model']
    dissipationFactor = config['dissipation']['factor'] 
    
    cellCountX = config['cellCount']['x']
    cellCountY = config['cellCount']['y']
    
    CFL = config['CFL']
    timeIntegrator = config['timeIntegrator']
    
    filterType = config['filter']['type']
    filterFactor = config['filter']['factor']
    filterVariables = config['filter']['variables']
    
    # --------------------------------------------------------------------------------------------------------------------
    
    # 1. Construct the directory path based on the configuration parameters and create it if it doesn't exist
    directoryPath = './'
    
    # a. Level 1: Based on file type (solution data, visualization, logs)
    fileDirectories = {
        'solutionData': 'data',
        'visualization': 'visualization',
        'solverLog': 'data'
    }
    directoryPath += f'{fileDirectories[fileType]}/'
    
    # b. Level 2: Based on test case name (e.g., TGVortex, ShockTube, etc.)
    if testCaseName == 'TGVortex':
        testCaseConfig = config['testCaseConfig']
        machNumber = testCaseConfig['parameters']['initialMachNumber']
        directoryPath += f'{testCaseName}/Mach{machNumber:.2f}/'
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