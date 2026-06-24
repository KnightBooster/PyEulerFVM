import numpy as np
import h5py
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

from fileHandling.fileFinder import findFileFromConfig

def visualizeIsentropicVortex(solverConfig, fileIOConfig, iterationIndex=-1):
    plotDensity(solverConfig, fileIOConfig, iterationIndex)
    # animateDensity(solverConfig)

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
        iterationIndex = iterationsCount - iterationIndex - 2
    
    fig, ax = plt.subplots()

    colouredContour = ax.contourf(X, Y, density[iterationIndex], levels=np.linspace(0.4, 1.1, 100, endpoint=True), cmap='plasma')
    ax.contour(X, Y, density[iterationIndex], levels=np.linspace(0.4, 1.1, 25, endpoint=True), colors='black', linewidths=0.3, alpha=0.5)
    
    # Horizontal Colorbar
    cbar = plt.colorbar(colouredContour, orientation='vertical', pad=0.1)
    cbar.set_label('Density')
    
    ax.set_title(f'Solution Time: {solutionTime[iterationIndex]:.4f}', fontsize=16)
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
    
def animateDensity(solverConfig):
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
    
    fig, ax = plt.subplots()

    def update(frame):
        ax.clear()
        colouredContour = ax.contourf(X, Y, density[frame], levels=np.linspace(0.4, 1.2, 100, endpoint=True), cmap='plasma')
        ax.contour(X, Y, density[frame], levels=np.linspace(0.4, 1.2, 25, endpoint=True), colors='black', linewidths=0.3, alpha=0.5)
        
        # Horizontal Colorbar
        cbar = plt.colorbar(colouredContour, orientation='vertical', pad=0.1)
        cbar.set_label('Density')
        
        ax.set_title(f'Solution Time: {solutionTime[frame]:.4f}', fontsize=16)
        ax.set_xlabel('x')
        ax.set_ylabel('y')
        ax.axvline(x=0, color='black', linewidth=0.5)
        ax.axhline(y=0, color='black', linewidth=0.5)
        ax.set_aspect('equal')
    
    anim = FuncAnimation(fig, update, frames=iterationsCount-1)
    
    plotFileDir = findFileFromConfig(solverConfig, 'visualization')[0]
    animFile = plotFileDir + f'density_evolution.mp4'
    
    print(f"Creating animation of density evolution and saving to {animFile} with dpi=300")
    anim.save(animFile, writer='ffmpeg', dpi=300, fps=24)
    plt.close()