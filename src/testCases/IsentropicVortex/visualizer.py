import numpy as np
import h5py
import matplotlib.pyplot as plt

from fileHandling.fileFinder import findFileFromConfig

def plotDensity(solverConfig, iterationIndex=-1):
    _, dataFile, _ = findFileFromConfig(solverConfig, 'solutionData')

    file = h5py.File(dataFile, 'r')
    density = file['rho']
    solutionTime = file['time'][:, 1]  # Extracting solution time from the 'time' dataset
    
    titleName = file.attrs['testCase']
    domainX, domainY = file.attrs['domain']
    cellWidthX, cellWidthY = file.attrs['cellWidth']
    cellCountX, cellCountY = file.attrs['physicalCellCount']

    x = np.linspace(domainX[0] + cellWidthX / 2, domainX[1] - cellWidthX / 2, cellCountX)
    y = np.linspace(domainY[0] + cellWidthY / 2, domainY[1] - cellWidthY / 2, cellCountY)

    X, Y = np.meshgrid(x, y, indexing='ij')

    iterationsCount = solutionTime.shape[0]
    if iterationIndex < 0:
        iterationIndex = iterationsCount - iterationIndex - 2
    
    fig, ax = plt.subplots()

    colouredContour = ax.contourf(X, Y, density[iterationIndex], levels=100, cmap='plasma')
    ax.contour(X, Y, density[iterationIndex], levels=25, colors='black', linewidths=0.5, alpha=0.7, vmin=np.min(density[iterationIndex]), vmax=np.max(density[iterationIndex]))
    
    # Horizontal Colorbar
    cbar = plt.colorbar(colouredContour, orientation='vertical', pad=0.1)
    cbar.set_label('Density')
    
    ax.set_title(f'{titleName}: Density Field at time {solutionTime[iterationIndex]:.4f}', fontsize=16)
    ax.set_xlabel('x')
    ax.set_ylabel('y')
    ax.axvline(x=0, color='black', linewidth=0.5)
    ax.axhline(y=0, color='black', linewidth=0.5)
    
    ax.set_aspect('equal')
    plt.tight_layout()
    
    plotFileDir = findFileFromConfig(solverConfig, 'visualization')[0]
    plotFile = plotFileDir + f'density_t={solutionTime[iterationIndex]:.4f}s.png'
    
    print(f"Density plot created for iteration {iterationIndex}. Saving to {plotFile} with dpi=300")
    plt.savefig(f'{plotFile}', dpi=300)
    plt.close()