import h5py
from fileHandling.fileFinder import findFileFromConfig

def initializeH5Database(solverConfig, testCaseConfig, fileIOConfig, grid):
    testCaseName = solverConfig['testCaseName']
    numericalFluxScheme = solverConfig['numericalFluxScheme']
    reconstructionMethod = solverConfig['reconstructionMethod']
    slopeLimiter = solverConfig['slopeLimiter']
    cellCountX = solverConfig['cellCount']['x']
    cellCountY = solverConfig['cellCount']['y']
    cfl = solverConfig['CFL']
    timeIntegrator = solverConfig['timeIntegrator']
    filterType = solverConfig['filter']['type']
    filterFactor = solverConfig['filter']['factor']

    _, fileName, _ = findFileFromConfig(solverConfig, fileIOConfig, 'solutionData')
    
    timeFrame = testCaseConfig['timeFrame']
    boundaryConfig = testCaseConfig['boundary']
    physicsConfig = testCaseConfig['physicsConfig']
    domain = testCaseConfig['domain']
    
    domainX, domainY = domain['x'], domain['y']
    gamma = physicsConfig['gamma']
    
    # -----------------------------------------------------------------------------------------------------------------------------------------------------------------
    
    with h5py.File(fileName, 'w') as file:
        shape = (0, cellCountX, cellCountY)
        maxshape = (None, cellCountX, cellCountY)
        chunks = (1, cellCountX, cellCountY)

        file.create_dataset('rho',  shape=shape, maxshape=maxshape, chunks=chunks, dtype='float64')
        file.create_dataset('rhoU', shape=shape, maxshape=maxshape, chunks=chunks, dtype='float64')
        file.create_dataset('rhoV', shape=shape, maxshape=maxshape, chunks=chunks, dtype='float64')
        file.create_dataset('rhoE', shape=shape, maxshape=maxshape, chunks=chunks, dtype='float64')

        file.create_dataset('time', shape=(0, 3), maxshape=(None, 3), chunks=(1, 3), dtype='float64')
        
        file.attrs['testCase'] = testCaseName
        file.attrs['numericalFlux'] = numericalFluxScheme
        file.attrs['reconstructionMethod'] = reconstructionMethod
        file.attrs['slopeLimiterType'] = slopeLimiter
        file.attrs['CFL'] = cfl
        
        file.attrs['ghostCellCount'] = grid.ghostCellCount
        file.attrs['domain'] = (domainX, domainY)
        file.attrs['cellWidth'] = (grid.cellWidthX, grid.cellWidthY)
        file.attrs['physicalCellCount'] = (cellCountX, cellCountY)

        file.attrs['gamma'] = gamma
        file.attrs['boundaryType'] = [(face, boundaryConfig[face]['type']) for face in boundaryConfig]
        file.attrs['conservedVariables'] = ['rho', 'rhoU', 'rhoV', 'rhoE']
        file.attrs['filterType'] = filterType
        file.attrs['filterFactor'] = filterFactor

        file.attrs['timeFrame'] = timeFrame
        file.attrs['timeIntegrationScheme'] = timeIntegrator
        file.attrs['labels'] = ['timeStep', 'solutionTime', 'computationTime']
    
    print(f"HDF5 database initialized at: {fileName}")
    
    return fileName
        
def appendToH5Database(fileName, physicalCellsSolution, currentTime, timeStep, computationTime):
    with h5py.File(fileName, 'a') as f:
        rho  = f['rho']
        rhoU = f['rhoU']
        rhoV = f['rhoV']
        rhoE = f['rhoE']
        time = f['time']

        t = rho.shape[0]

        # --- Resize ---
        for dset in (rho, rhoU, rhoV, rhoE):
            dset.resize(t + 1, axis=0)

        time.resize(t + 1, axis=0)

        # --- Assign ---
        rho[t]  = physicalCellsSolution[0]
        rhoU[t] = physicalCellsSolution[1]
        rhoV[t] = physicalCellsSolution[2]
        rhoE[t] = physicalCellsSolution[3]

        time[t] = [timeStep, currentTime, computationTime]