import os

def findFileFromConfig(config, fileType):
    fileNames = {
        'solutionData': 'solution.h5',
        'visualization': 'None',
        'solverLog': 'simulation.log'
    }
    
    fileDirectories = {
        'solutionData': 'data',
        'visualization': 'visualization',
        'solverLog': 'data'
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
    
    filterType = config['filterType']
    
    if dissipationModel not in [None, 'None'] and dissipationFactor != 0:
        numericalFluxScheme = numericalFluxScheme + f"/{dissipationFactor}x{dissipationModel}"
    
    # 1. Construct the directory path based on the configuration parameters and create it if it doesn't exist
    directoryPath = f'./{fileDirectories[fileType]}/{testCaseName}/{numericalFluxScheme}/{reconstructionMethod}_{slopeLimiter}/{timeIntegrator}/CFL{CFL}/{cellCountX}x{cellCountY}cells/'
    
    # 1.5 If the file type is visualization, further categorize it based on whether filtering is applied or not
    if fileType == 'visualization' and filterType not in [None, 'None']:
        directoryPath = directoryPath + f'filtered_{filterType}/'
    elif fileType == 'visualization' and filterType in [None, 'None']:
        directoryPath = directoryPath + f'unfiltered/'

    os.makedirs(directoryPath, exist_ok=True)
    
    # 2. Construct the full file path
    filePath = os.path.join(directoryPath, fileNames[fileType])
    
    # 2.5 If filtering is applied, modify the file path of solution data and log files to include the filter type
    if filterType not in [None, 'None']:
        if fileType == 'solutionData':
            filePath = filePath.replace('.h5', f'_filtered_{filterType}.h5')
        elif fileType == 'solverLog':
            filePath = filePath.replace('.log', f'_filtered_{filterType}.log')

    # 3. Check if the file already exists
    if not os.path.exists(filePath):
        fileExists = False
    else:
        fileExists = True
        
    return directoryPath, filePath, fileExists