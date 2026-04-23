import h5py

def initializeH5Database(fileName, solverConfig, testCaseConfig, grid):
    testCaseName = solverConfig['testCaseName']
    numericalFluxScheme = solverConfig['numericalFluxScheme']
    reconstructionMethod = solverConfig['reconstructionMethod']
    slopeLimiter = solverConfig['slopeLimiter']
    cellCountX = solverConfig['cellCountX']
    cellCountY = solverConfig['cellCountY']
    cfl = solverConfig['CFL']
    timeIntegrator = solverConfig['timeIntegrator']
    
    timeFrame = testCaseConfig['timeFrame']
    boundaryConfig = testCaseConfig['boundary']
    physicsConfig = testCaseConfig['physicsConfig']
    domain = testCaseConfig['domain']
    
    domainX, domainY = domain['x'], domain['y']
    gamma = physicsConfig['gamma']
    
    # -----------------------------------------------------------------------------------------------------------------------------------------------------------------
    
    with h5py.File(fileName, 'w') as solutionFile:
        solutionDataset = solutionFile.create_dataset(
            'solution', 
            shape=(0, 4, cellCountX, cellCountY),
            maxshape=(None, 4, cellCountX, cellCountY),
            chunks=(1, 4, cellCountX, cellCountY),
            dtype='float64'
        )

        timeDataset = solutionFile.create_dataset(
            'time',
            shape=(0, 3),
            maxshape=(None, 3),
            chunks=(1, 3),
            dtype='float64'
        )
        
        solutionDataset.attrs['testCase'] = testCaseName
        solutionDataset.attrs['numericalFlux'] = numericalFluxScheme
        solutionDataset.attrs['reconstructionMethod'] = reconstructionMethod
        solutionDataset.attrs['slopeLimiterType'] = slopeLimiter
        solutionDataset.attrs['CFL'] = cfl
        
        solutionDataset.attrs['ghostCellCount'] = grid.ghostCellCount
        solutionDataset.attrs['domain'] = (domainX, domainY)
        solutionDataset.attrs['cellWidth'] = (grid.cellWidthX, grid.cellWidthY)
        solutionDataset.attrs['physicalCellCount'] = (cellCountX, cellCountY)

        solutionDataset.attrs['gamma'] = gamma
        solutionDataset.attrs['boundaryType'] = [(face, boundaryConfig[face]['type']) for face in boundaryConfig]
        solutionDataset.attrs['dataLabels'] = ['rho', 'rhoU', 'rhoV', 'rhoE']

        timeDataset.attrs['timeFrame'] = timeFrame
        timeDataset.attrs['timeIntegrationScheme'] = timeIntegrator
        timeDataset.attrs['labels'] = ['timeStep', 'solutionTime', 'computationTime']
    
    print(f"HDF5 database initialized at: {fileName}")
        
def appendToH5Database(fileName, physicalCellsSolution, currentTime, timeStep, computationTime, logging=False):
    with h5py.File(fileName, 'a') as solutionFile:
        solutionDataset = solutionFile['solution']
        timeDataset = solutionFile['time']

        currentSolutionCount = solutionDataset.shape[0]

        solutionDataset.resize(currentSolutionCount + 1, axis=0)
        timeDataset.resize(currentSolutionCount + 1, axis=0)

        solutionDataset[currentSolutionCount] = physicalCellsSolution
        timeDataset[currentSolutionCount] = [timeStep, currentTime, computationTime]
        
    if logging:
        print(f"Appended solution at time {currentTime:.4f} to HDF5 database: {fileName}")