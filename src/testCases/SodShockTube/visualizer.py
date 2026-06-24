import matplotlib.pyplot as plt
import numpy as np
import h5py

from fileHandling.fileFinder import findFileFromConfig
from physics.conversions import convertConservativeToPrimitive

def plotSodShockTube(solverConfig, fileIOConfig, iterationIndex=-1):
    exactSolutionFile = './src/testCases/SodShockTube/ExactSolution/solution.dat'
    
    exactSolution = np.loadtxt(exactSolutionFile, skiprows=9)
    exactCellCentres = exactSolution[:, 0]
    exactDensity = exactSolution[:, 1]
    exactPressure = exactSolution[:, 2]
    exactVelocity = exactSolution[:, 3]
    exactInternalEnergy = exactSolution[:, 4]
    
    _, dataFile, _ = findFileFromConfig(solverConfig, fileIOConfig, 'solutionData')
    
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
    
    plotFileDir = findFileFromConfig(solverConfig, fileIOConfig, 'visualization')[0]
    plotFile = f'{plotFileDir}comparison_t=0.2s.pdf'
    
    # Final Time Step Conservative and Primitive Variables
    
    velocityX = momentumX / density
    velocityY = momentumY / density
    pressure = (gamma - 1) * (totalEnergy - (0.5 * density * (velocityX**2 + velocityY**2)))
    
    internalEnergy = pressure / ((gamma - 1) * density)
    
    plt.style.use('./styles/thesis.mplstyle')
    fig, ax = plt.subplots(
        nrows=2,
        ncols=2,
        figsize=(6.2, 5.0),
        squeeze=False,
        constrained_layout=True,
    )
    
    x = np.linspace(domainX[0] + cellWidthX / 2, domainX[1] - cellWidthX / 2, cellCountX)
    
    exactValues = [exactDensity, exactInternalEnergy, exactVelocity, exactPressure]
    simulatedValues = [density, internalEnergy, velocityX, pressure]
    titles = ['Density', 'Internal Energy', 'Velocity', 'Pressure']
    for i in range(2):
        for j in range(2):
            idx = i * 2 + j
            ax[i, j].plot(x, simulatedValues[idx], label='Simulated', linewidth=1, linestyle='--', color='black')
            ax[i, j].plot(exactCellCentres, exactValues[idx], label='Exact', linewidth=0.8, linestyle='-', color='black', alpha=0.7)
            ax[i, j].set_xlabel('x')
            ax[i, j].set_ylabel(titles[idx])
            ax[i, j].legend()
            ax[i, j].grid()
    
    plt.savefig(plotFile, dpi=300)
    print(f"Plot saved to {plotFile}")
    plt.close()