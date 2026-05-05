import matplotlib.pyplot as plt
import numpy as np
import h5py

from fileHandling.fileFinder import findFileFromConfig
from physics.conversions import convertConservativeToPrimitive

def plotSodShockTube(solverConfig, iterationIndex=-1):
    exactSolutionFile = './src/testCases/SodShockTube/ExactSolution/solution.dat'
    
    exactSolution = np.loadtxt(exactSolutionFile, skiprows=9)
    exactCellCentres = exactSolution[:, 0]
    exactDensity = exactSolution[:, 1]
    exactPressure = exactSolution[:, 2]
    exactVelocity = exactSolution[:, 3]
    exactInternalEnergy = exactSolution[:, 4]
    
    _, dataFile, _ = findFileFromConfig(solverConfig, 'solutionData')
    
    file = h5py.File(dataFile, 'r')
    iterationIndex = -1
    density = file['rho'][iterationIndex]
    momentumX = file['rhoU'][iterationIndex]
    momentumY = file['rhoV'][iterationIndex]
    totalEnergy = file['rhoE'][iterationIndex]
    
    gamma = file.attrs['gamma']
    domainX, _ = file.attrs['domain']
    cellWidthX, _ = file.attrs['cellWidth']
    cellCountX, _ = file.attrs['physicalCellCount']
    
    plotFileDir = findFileFromConfig(solverConfig, 'visualization')[0]
    plotFile = f'{plotFileDir}comparison_t=2s.png'
    
    # Final Time Step Conservative and Primitive Variables
    
    velocityX = momentumX / density
    velocityY = momentumY / density
    pressure = (gamma - 1) * (totalEnergy - (0.5 * density * (velocityX**2 + velocityY**2)))
    
    internalEnergy = pressure / ((gamma - 1) * density)
    
    fig, ax = plt.subplots(2, 2, figsize=(12, 8))
    x = np.linspace(domainX[0] + cellWidthX / 2, domainX[1] - cellWidthX / 2, cellCountX)
    
    exactValues = [exactDensity, exactInternalEnergy, exactVelocity, exactPressure]
    simulatedValues = [density, internalEnergy, velocityX, pressure]
    titles = ['Density', 'Internal Energy', 'Velocity', 'Pressure']
    for i in range(2):
        for j in range(2):
            idx = i * 2 + j
            ax[i, j].plot(x, simulatedValues[idx], label='Simulated', linewidth=2, linestyle='--', color='red')
            ax[i, j].plot(exactCellCentres, exactValues[idx], label='Exact', linewidth=1.5, linestyle='-', color='black')
            ax[i, j].set_title(titles[idx], fontsize=14)
            ax[i, j].legend(fontsize=12)
            ax[i, j].set_xlabel('x', fontsize=12)
            ax[i, j].grid()
    
    plt.tight_layout()
    plt.savefig(plotFile, dpi=300)
    print(f"Plot saved to {plotFile}")
    plt.close()