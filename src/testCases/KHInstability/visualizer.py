import numpy as np
import h5py
import matplotlib.pyplot as plt

from fileHandling.fileFinder import findFileFromConfig

plt.style.use('./styles/thesis.mplstyle')

def plotDensity(solverConfig, fileIOConfig, iterationIndex=-1):
    _, dataFile, _ = findFileFromConfig(solverConfig, fileIOConfig, 'solutionData')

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
        iterationIndex = iterationsCount + iterationIndex
    
    cmapStyle = 'cividis'
    fig, ax = plt.subplots()

    colouredContour = ax.contourf(X, Y, density[iterationIndex], levels=100, cmap=cmapStyle)
    colouredContour.set_rasterized(True)    
    
    # Horizontal Colorbar
    cbar = plt.colorbar(colouredContour, orientation='horizontal', pad=0.22, aspect=30, shrink=0.8)
    cbar.set_label('Density')
    
    # ax.set_title(f'Solution Time: {solutionTime[iterationIndex]:.4f}')

    ax.set_xlim(-1.0, 1.0)
    ax.set_ylim(0.2, 0.8)
    
    ax.set_aspect('equal')
    plt.tight_layout()
    
    plotFileDir = findFileFromConfig(solverConfig, fileIOConfig, 'visualization')[0]
    plotFile = plotFileDir + f'density_t={solutionTime[iterationIndex]:.4f}s.pdf'
    
    print(f"Density plot created for iteration {iterationIndex}. Saving to {plotFile} with dpi=600")
    plt.savefig(f'{plotFile}', dpi=600)
    plt.close()