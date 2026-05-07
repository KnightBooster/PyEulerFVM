import argparse
from typing import Literal
from rich import print
from rich.console import Console

from datetime import datetime

from itertools import product

from simulator import runSimulation
from fileHandling.fileFinder import findFileFromConfig
from testCases import importTestCaseConfig, testCases
from meshing.cellCounter import computeCellCountXY

def printSolverPrefix(config) -> Literal['SimulationSkipped'] | Literal['SimulationExecuted']:
    #! Print configuration summary
    console = Console()
    console.print(f"\n[bold cyan]Test Case: [/bold cyan][bold magenta]{testCases[currentTestCaseIndex]['displayName']}[/bold magenta]", end=' | ')
    console.print(f"[bold cyan]Numerical Flux Scheme: [/bold cyan][bold magenta]{config['numericalFluxScheme']}[/bold magenta]", end=' | ')
    console.print(f"[bold cyan]Reconstruction Method: [/bold cyan][bold magenta]{config['reconstructionMethod']}[/bold magenta]", end=' | ')
    console.print(f"[bold cyan]Slope Limiter: [/bold cyan][bold magenta]{config['slopeLimiter']}[/bold magenta]", end=' | ')
    console.print(f"[bold cyan]Cell Count: [/bold cyan][bold magenta]({config['cellCount']['x']}, {config['cellCount']['y']})[/bold magenta]", end=' | ')
    console.print(f"[bold cyan]Filter Type: [/bold cyan][bold magenta]{config['filter']['type']} with factor {config['filter']['factor']:.1f}[/bold magenta]")

    SIMSTATUS = 'NotExecuted'
    _, fileName, fileExists = findFileFromConfig(config, 'solutionData')
        
    console.print(f"[bold cyan]Solution Data File: [/bold cyan][bold magenta]{fileName}[/bold magenta]")
    if fileExists and not flags['forceRerun']:
        console.print(f"[bold red]Existing solution data file detected. Simulation will be skipped since forceRerun flag is not set.[/bold red]")
        SIMSTATUS = "SimulationSkipped"
    elif fileExists and flags['forceRerun']:
        console.print(f"[bold yellow]Existing solution data file detected. However, forceRerun flag is set, so the simulation will be rerun and the existing file will be overwritten.[/bold yellow]")
        SIMSTATUS = "SimulationExecuted"
    else:
        console.print(f"[bold green]No existing solution data file detected. Simulation will be executed and data will be saved.[/bold green]")
        SIMSTATUS = "SimulationExecuted"
    print("-" * 150)
    
    return SIMSTATUS

# List of available test cases:
# 1: Sod Shock Tube
# 2: Shu-Osher Problem
# 3: Rayleigh-Taylor Instability
# 4: Taylor-Green Vortex
# 5: Kelvin-Helmholtz Instability
# 6: Isentropic Vortex

currentTestCaseIndex = 1
flags = {
    'forceRerun': True,
}

cellCounts1D = (
    64,
    128,
    256,
    512,
    1024,
    2048,
    # 4096,
)

cellCounts2D = (
    16,
    32,
    64,
    128,
    256,
    # 512,
    # 1024,
)

cellBasedFluxSchemes = (
    'KEP',
    'KEEP',
    'FourthOrderKEP',
    'FourthOrderKEEP',
)

riemannFluxSchemes = (
    # 'Averaging',
    'Rusanov',
    'Roe',
    'RKEP',
)

reconstructionMethods = (
    # 'PiecewiseConstant',
    'LinearPolynomial',
    # 'QuadraticPolynomial',
    # 'WENO-3',
)

filterTypes = {
    # 'sixthOrderCompact',
    'threePointSmoothing',
    'None',
}

# currentFluxSchemes = cellBasedFluxSchemes
currentFluxSchemes = riemannFluxSchemes
if currentFluxSchemes == cellBasedFluxSchemes:
    reconstructionMethods = ('PiecewiseConstant',)  # Reconstruction is not needed for cell-based flux schemes

cellCount = cellCounts2D if testCases[currentTestCaseIndex]['dimension'] == '2D' else cellCounts1D
cases = product(currentFluxSchemes, reconstructionMethods, filterTypes, cellCount)

runLogFile = './logs/runLog_' + datetime.now().strftime("%Y%m%d_%H%M%S") + '.log'
for case in cases:
    testCaseName = testCases[currentTestCaseIndex]['name']
    testCaseConfig = importTestCaseConfig(testCaseName)

    fluxScheme, reconstructionMethod, filterType, cellCount = case
    cellCountX, cellCountY = computeCellCountXY(testCaseConfig['domain'], cellCount, testCases[currentTestCaseIndex]['dimension'])

    solverConfig = {
        'testCaseName': testCaseName,
        'numericalFluxScheme': fluxScheme,
        'dissipation': {
            'model': 'None',
            'factor': 0,
        },
        'filter': {
            'type': filterType,
            'factor': 1.0,
        },
        'reconstructionMethod': reconstructionMethod,
        'slopeLimiter': 'vanAlbada',
        'cellCount': {
            'x': cellCountX,
            'y': cellCountY,
        },
        'CFL': 0.3,
        'timeIntegrator': 'SSPRK3',
        'saveInterval': 10,
        
        'testCaseConfig': testCaseConfig,
    }
    
    with open(runLogFile, 'a') as f:
        f.write("=" * 150 + "\n")
        f.write(f"Test Case: {testCases[currentTestCaseIndex]['displayName']}\n")
        f.write(f"Numerical Flux Scheme: {fluxScheme} | Reconstruction Method: {reconstructionMethod} | Slope Limiter: {solverConfig['slopeLimiter']}\n")
        f.write(f"Filter: {filterType} | Filter Factor: {solverConfig['filter']['factor']}\n")
        f.write(f"Time Integrator: {solverConfig['timeIntegrator']} | CFL: {solverConfig['CFL']}\n")
        f.write(f"Cell Count: ({cellCountX}, {cellCountY})\n")

    SIMSTATUS = printSolverPrefix(solverConfig)
    if SIMSTATUS == 'SimulationExecuted':
        runComplete, finalValidTime, finalTimeIdx = runSimulation(solverConfig, testCaseConfig)

    with open(runLogFile, 'a') as f:
        f.write(f"Final Valid Time: {finalValidTime:.4f} seconds | Final Time Index: {finalTimeIdx}\n")
        f.write(f"SIMULATION COMPLETED?: {'TRUE' if runComplete else 'FALSE'}\n")
    
    iterationIdx = finalTimeIdx
    visualizer = testCaseConfig['visualizer']
    visualizer(solverConfig, iterationIndex=iterationIdx)