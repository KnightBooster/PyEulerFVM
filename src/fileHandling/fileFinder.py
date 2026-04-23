import os

def findFileFromConfig(config, fileType='solutionData'):
    fileNames = {
        'solutionData': 'solution.h5',
        'densityPlot': 'densityPlot.png',
        'densityAnimation': 'densityAnimation.mp4'
    }
    
    fileDirectories = {
        'solutionData': 'data',
        'densityPlot': 'plots',
        'densityAnimation': 'plots'
    }
        
    testCaseName = config['testCaseName']
    
    numericalFluxScheme = config['numericalFluxScheme']
    reconstructionMethod = config['reconstructionMethod']
    slopeLimiter = config['slopeLimiter']
    
    cellCountX = config['cellCountX']
    cellCountY = config['cellCountY']
    
    CFL = config['CFL']
    timeIntegrator = config['timeIntegrator']
    
    directory = f'./{fileDirectories[fileType]}/{testCaseName}/{numericalFluxScheme}/{reconstructionMethod}_{slopeLimiter}/{timeIntegrator}/CFL{CFL}/{cellCountX}x{cellCountY}cells/'
    os.makedirs(directory, exist_ok=True)
    
    file = os.path.join(directory, fileNames[fileType])
    if not os.path.exists(file):
        fileExists = False
    else:
        fileExists = True
        
    return directory, file, fileExists