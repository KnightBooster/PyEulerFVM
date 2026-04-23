from simulator import runSimulation
from fileHandling.fileFinder import findFileFromConfig
from visualizer import plotDensity, animateDensity

testCases = {
    1: 'SodShockTube',
    2: 'RTInstability',
    3: 'UniformFlow',
    4: 'UniformAdvection',
    5: 'TGVortex1',
    6: 'TGVortex2',
    7: 'ShuOsher',
    8: 'KHInstability',
    9: 'IsentropicVortex'
}
currentTestCaseIndex = 9

cellCounts = (
    (16, 16),
    (32, 32),
    (64, 64),
    (128, 128),
    (256, 256)
)

fluxSchemes = (
    'KEP',
    'KEEP',
)

reconstructionMethods = (
    'FirstOrder',
    'LinearPolynomial',
)

flags = {
    'densityPlot': True,
    'densityAnimation': True,
    
    'redoPlot': False,
    'redoAnimation': False,
    
    'plotContourLines': True,
    'plotOrigin': True,
}

for reconstructionMethod in reconstructionMethods:
    for fluxScheme in fluxSchemes:
        for cellCountX, cellCountY in cellCounts:
            config = {
                'testCaseName': testCases[currentTestCaseIndex],
                
                'numericalFluxScheme': fluxScheme,
                'reconstructionMethod': reconstructionMethod,
                'slopeLimiter': 'None',
                
                'cellCountX': cellCountX,
                'cellCountY': cellCountY,
                
                'CFL': 0.3,
                'timeIntegrator': 'SSPRK3',
                
                'saveData': True,
                'saveInterval': 10,
            }
            
            print("="*150)
            print(f"Test Case: {config['testCaseName']} | Numerical Flux Scheme: {config['numericalFluxScheme']} | Reconstruction Method: {config['reconstructionMethod']} | Slope Limiter: {config['slopeLimiter']} | Cell Count: ({cellCountX}, {cellCountY})")
            
            simulationStatus = runSimulation(config)
            if simulationStatus == 'NotExecuted':
                print(f"Simulation data file already exists. \t\tFile: {findFileFromConfig(config, 'solutionData')[1]}")
            elif simulationStatus == 'SimulationCompleted':
                dataFile = findFileFromConfig(config, 'solutionData')[1]
                print(f"Simulation completed. \t\t\t\tData saved to {dataFile}.")
            
            densityPlotExists = findFileFromConfig(config, 'densityPlot')[2]
            if flags['densityPlot'] and (not densityPlotExists or flags['redoPlot']):
                plotDensity(config, iterationIndex=-1, showContourLines=flags['plotContourLines'], showOrigin=flags['plotOrigin'])
            else:
                print(f"Density plot already exists. \t\t\tFile: {findFileFromConfig(config, 'densityPlot')[1]}") if densityPlotExists else print("Density plotting is disabled by flags.")
            
            densityAnimationExists = findFileFromConfig(config, 'densityAnimation')[2]
            if flags['densityAnimation'] and (not densityAnimationExists or flags['redoAnimation']):
                animateDensity(config, showContourLines=flags['plotContourLines'], showOrigin=flags['plotOrigin'])
            else:
                print(f"Density animation already exists. \t\tFile: {findFileFromConfig(config, 'densityAnimation')[1]}") if densityAnimationExists else print("Density animation is disabled by flags.")