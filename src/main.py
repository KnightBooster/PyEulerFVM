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

from numericalFlux import fluxSchemes
from reconstruction import reconstructionSchemes
from filtering import filterTypes

def printSolverPrefix(config, cases, forceRun: bool, fileIOConfig: dict) -> Literal['SimulationSkipped'] | Literal['SimulationExecuted']:
    #! Print configuration summary
    console = Console()
    console.print(f"\n[bold cyan]Current Run:[/bold cyan] [bold magenta]Case {cases.index(case) + 1} of {len(list(cases))}[/bold magenta]", end='\n')

    console.print(f"[bold cyan]Test Case: [/bold cyan][bold magenta]{testCases[currentTestCaseIndex]['displayName']}[/bold magenta]", end='\n')

    console.print(f"[bold cyan]Numerical Flux Scheme: [/bold cyan][bold magenta]{fluxSchemes[config['numericalFluxScheme']]['displayName']}[/bold magenta]", end=' | ')
    console.print(f"[bold cyan]Reconstruction Method: [/bold cyan][bold magenta]{reconstructionSchemes[config['reconstructionMethod']]['displayName']}[/bold magenta]", end=' | ')
    console.print(f"[bold cyan]Slope Limiter: [/bold cyan][bold magenta]{config['slopeLimiter']}[/bold magenta]", end=' | ')
    console.print(f"[bold cyan]Filter Type: [/bold cyan][bold magenta]{filterTypes[config['filter']['type']]['displayName']} with factor {config['filter']['factor']:.1f}[/bold magenta]")

    console.print(f"[bold cyan]Cell Count: [/bold cyan][bold magenta]({config['cellCount']['x']}, {config['cellCount']['y']})[/bold magenta]", end=' | ')
    console.print(f"[bold cyan]Time Integrator: [/bold cyan][bold magenta]{config['timeIntegrator']}[/bold magenta]", end=' | ')
    console.print(f"[bold cyan]CFL: [/bold cyan][bold magenta]{config['CFL']}[/bold magenta]", end='\n')

    SIMSTATUS = 'NotExecuted'
    _, fileName, fileExists = findFileFromConfig(config, fileIOConfig, 'solutionData')
        
    console.print(f"[bold cyan]Solution Data File: [/bold cyan][bold magenta]{fileName}[/bold magenta]")
    if fileExists and not forceRun:
        console.print(f"[bold red]Existing solution data file detected. Simulation will be skipped since forceRerun flag is not set.[/bold red]")
        SIMSTATUS = "SimulationSkipped"
    elif fileExists and forceRun:
        console.print(f"[bold yellow]Existing solution data file detected. However, forceRerun flag is set, so the simulation will be rerun and the existing file will be overwritten.[/bold yellow]")
        SIMSTATUS = "SimulationExecuted"
    else:
        console.print(f"[bold green]No existing solution data file detected. Simulation will be executed and data will be saved.[/bold green]")
        SIMSTATUS = "SimulationExecuted"
    print("-" * 150)
    
    return SIMSTATUS

#!--------------------- TEST CASES --------------------------------!

# List of available test cases:
# 1: Sod Shock Tube
# 2: Shu-Osher Problem
# 3: Rayleigh-Taylor Instability
# 4: Taylor-Green Vortex
# 5: Kelvin-Helmholtz Instability
# 6: Isentropic Vortex
# 7: Kelvin-Helmholtz Instability 2
currentTestCaseIndex = 1

parser = argparse.ArgumentParser(description="Euler 2D Solver")
parser.add_argument('--forceRerun', type=bool, default=False, help='Force rerun of simulations even if solution data file already exists')
parser.add_argument('--log', type=bool, default=False, help='Enable logging of simulation runs to a file')
parser.add_argument('--testCase', type=int, default=currentTestCaseIndex, help='Index of the test case to run')
parser.add_argument('--customDirs', type=bool, default=False, help='Flag to indicate whether to use custom directories for data and visualization output')
parser.add_help = True
args = parser.parse_args()

dataDirectory = './data'
visualizationDirectory = './visualization'
logDirectory = './logs'

if args.customDirs:
    userInput = input(f"Enter the directory path for storing solution data files (default: {dataDirectory}): ")
    if userInput.strip() != '':
        dataDirectory = userInput.strip()
    
    userInput = input(f"Enter the directory path for storing visualization output files (default: {visualizationDirectory}): ")
    if userInput.strip() != '':
        visualizationDirectory = userInput.strip()
        
    userInput = input(f"Enter the directory path for storing log files (default: {logDirectory}): ")
    if userInput.strip() != '':
        logDirectory = userInput.strip()

fileIOConfig = {
    'dataDirectory': dataDirectory,
    'visualizationDirectory': visualizationDirectory,
    'logDirectory': logDirectory,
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
    # 16,
    # 32,
    # 64,
    # 128,
    256,
    # 512,
    # 1024,
)

cellBasedFluxSchemes = (
    # 'KEP',
    # 'KEEP',
    # 'FourthOrderKEP',
    # 'FourthOrderKEEP',
)

riemannFluxSchemes = (
    # 'Averaging',
    # 'Rusanov',
    'Roe',
    # 'RKEP',
)

reconstructionMethods = (
    # 'PiecewiseConstant',
    'LinearPolynomial',
)

filters = {
    # 'SixthOrderCompact',
    # 'ThreePointSmoothing',
    'None',
}

cellCount = cellCounts2D if testCases[currentTestCaseIndex]['dimension'] == '2D' else cellCounts1D
riemannCases = product(riemannFluxSchemes, reconstructionMethods, filters, cellCount)
centralCases = product(cellBasedFluxSchemes, ['PiecewiseConstant',], filters, cellCount)
cases = list(centralCases) + list(riemannCases)

if args.log:
    runLogFile = './logs/runLog_' + datetime.now().strftime("%Y%m%d_%H%M%S") + '.log'
    with open(runLogFile, 'w') as f:
        f.write(f"Run Log for Euler 2D Solver - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Total Cases to run: {len(list(cases))}\n")
        f.write("=" * 150 + "\n")        

for case in cases:
    testCaseName = testCases[currentTestCaseIndex]['name']
    testCaseConfig = importTestCaseConfig(testCaseName)

    fluxScheme, reconstructionMethod, filterType, cellCount = case
    cellCountX, cellCountY = computeCellCountXY(testCaseConfig['domain'], cellCount, testCases[currentTestCaseIndex]['dimension'])

    if fluxScheme in cellBasedFluxSchemes:
        reconstructionMethod = 'PiecewiseConstant'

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
            'variables': [
                'rho',
                'u',
                'v',
                'p',
            ],
            'whenToApply': 'afterEachRKStage',
            # 'whenToApply': 'afterAllRKStages',
        },
        'reconstructionMethod': reconstructionMethod,
        'slopeLimiter': 'None',
        'cellCount': {
            'x': cellCountX,
            'y': cellCountY,
        },
        'CFL': 0.3,
        'timeIntegrator': 'SSPRK3',
        'saveInterval': 100,
        
        'testCaseConfig': testCaseConfig,
    }
    if reconstructionMethod == 'LinearPolynomial' and fluxScheme in riemannFluxSchemes:
        solverConfig['slopeLimiter'] = 'vanAlbada'
        
    dataFileDir, dataFile, fileExists = findFileFromConfig(solverConfig, fileIOConfig, 'solutionData')
    
    if args.log:
        with open(runLogFile, 'a') as f:
            f.write("=" * 150 + "\n")
            f.write(f"Current run case {cases.index(case) + 1} of {len(list(cases))}\n")
            f.write(f"Test Case: {testCases[currentTestCaseIndex]['displayName']}\n")
            f.write(f"Numerical Flux Scheme: {fluxScheme} | Reconstruction Method: {reconstructionMethod} | Slope Limiter: {solverConfig['slopeLimiter']}\n")
            f.write(f"Filter: {filterType} | Filter Factor: {solverConfig['filter']['factor']}\n")
            f.write(f"Time Integrator: {solverConfig['timeIntegrator']} | CFL: {solverConfig['CFL']}\n")
            f.write(f"Cell Count: ({cellCountX}, {cellCountY})\n")

    SIMSTATUS = printSolverPrefix(solverConfig, cases, args.forceRerun, fileIOConfig)
    # SIMSTATUS = 'SimulationSkipped'
    if SIMSTATUS == 'SimulationExecuted':
        runComplete, finalValidTime, finalIterationWrittenCount = runSimulation(solverConfig, testCaseConfig, fileIOConfig)
        finalTimeIdx = finalIterationWrittenCount - 1
        # finalTimeIdx = 0
    elif SIMSTATUS == 'SimulationSkipped':
        runComplete = False
        finalValidTime = 0.0
        finalTimeIdx = -1
        # If the simulation is skipped, we can still visualize the existing results

    if args.log:
        with open(runLogFile, 'a') as f:
            f.write(f"Final Valid Time: {finalValidTime:.4f} seconds | Final Time Index: {finalTimeIdx}\n")
            f.write(f"SIMULATION COMPLETED?: {'TRUE' if runComplete else 'FALSE'}\n")
    
    iterationIdx = finalTimeIdx
    visualizer = testCaseConfig['visualizer']
    visualizer(solverConfig, fileIOConfig, iterationIndex=iterationIdx)