import os

import h5py
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

from fileHandling.fileFinder import findFileFromConfig

def plotDensity(solverConfig, iterationIndex=-1, showContourLines=False, showOrigin=False):
    _, dataFile, _ = findFileFromConfig(solverConfig, 'solutionData')
    plotDirectory, plotFile, _ = findFileFromConfig(solverConfig, 'densityPlot')
    os.makedirs(plotDirectory, exist_ok=True)

    file = h5py.File(dataFile, 'r')
    solutionData = file['solution']
    timeData = file['time']

    titleName = solutionData.attrs['testCase']
    
    domainX, domainY = solutionData.attrs['domain']
    cellCountX, cellCountY = solutionData.attrs['physicalCellCount']
    cellWidthX, cellWidthY = solutionData.attrs['cellWidth']

    x = np.linspace(domainX[0] + cellWidthX / 2, domainX[1] - cellWidthX / 2, cellCountX)
    y = np.linspace(domainY[0] + cellWidthY / 2, domainY[1] - cellWidthY / 2, cellCountY)

    X, Y = np.meshgrid(x, y, indexing='ij')

    density = solutionData[:, 0]
    solutionTime = timeData[:, 1]
    
    iterationsCount = solutionTime.shape[0]
    if iterationIndex < 0:
        iterationIndex = iterationsCount - iterationIndex - 2
    
    fig, ax = plt.subplots()

    colouredContour = ax.contourf(X, Y, density[iterationIndex], levels=100, cmap='plasma')
    if showContourLines:
        ax.contour(X, Y, density[iterationIndex], levels=25, colors='black', linewidths=0.5, alpha=0.7, vmin=np.min(density[iterationIndex]), vmax=np.max(density[iterationIndex]))
    
    # Horizontal Colorbar
    cbar = plt.colorbar(colouredContour, orientation='horizontal', pad=0.1, aspect=30)
    cbar.set_label('Density')
    
    ax.set_title(f'{titleName}: Density Field at time {solutionTime[iterationIndex]:.4f}', fontsize=16)
    ax.set_xlabel('x')
    ax.set_ylabel('y')
    
    if showOrigin:
        ax.axvline(x=0, color='black', linewidth=0.5)
        ax.axhline(y=0, color='black', linewidth=0.5)
    
    ax.set_aspect('equal')
    plt.tight_layout()
    
    print(f"Density plot created for iteration {iterationIndex}. \tSaving to {plotFile} with dpi=600")
    plt.savefig(f'{plotFile}', dpi=600)
    plt.close()

def animateDensity(solverConfig, showContourLines=False, showOrigin=False):
    _, dataFile, _ = findFileFromConfig(solverConfig, 'solutionData')
    animationDirectory, animationFile, _ = findFileFromConfig(solverConfig, 'densityAnimation')
    os.makedirs(animationDirectory, exist_ok=True)
    
    file = h5py.File(dataFile, 'r')
    solutionData = file['solution']
    timeData = file['time']

    solutionTime = timeData[:, 1]
    density = solutionData[:, 0]
    
    titleName = solutionData.attrs['testCase']

    domainX, domainY = solutionData.attrs['domain']
    cellCountX, cellCountY = solutionData.attrs['physicalCellCount']
    cellWidthX, cellWidthY = solutionData.attrs['cellWidth']

    x = np.linspace(domainX[0] + cellWidthX / 2, domainX[1] - cellWidthX / 2, cellCountX)
    y = np.linspace(domainY[0] + cellWidthY / 2, domainY[1] - cellWidthY / 2, cellCountY)

    X, Y = np.meshgrid(x, y, indexing='ij')

    fig, ax = plt.subplots()

    # Initial Frame Setup
    iterationIndex = 0
    
    colouredContour = ax.contourf(X, Y, density[iterationIndex], levels=100, cmap='plasma')
    if showContourLines:
        ax.contour(X, Y, density[iterationIndex], levels=25, colors='black', linewidths=0.5, alpha=0.7, vmin=np.min(density[iterationIndex]), vmax=np.max(density[iterationIndex]))
    
    cbar = plt.colorbar(colouredContour, orientation='horizontal', pad=0.1, aspect=30)
    cbar.set_label('Density')
    
    ax.set_title(f'{titleName}: Density Field at time {solutionTime[iterationIndex]:.4f}', fontsize=16)
    ax.set_xlabel('x')
    ax.set_ylabel('y')
    if showOrigin:
        ax.axvline(x=0, color='black', linewidth=0.5)
        ax.axhline(y=0, color='black', linewidth=0.5)

    ax.set_aspect('equal')
    
    def update(frame):
        ax.clear()

        colouredContour = ax.contourf(X, Y, density[frame], levels=100, cmap='plasma')
        if showContourLines:
            ax.contour(X, Y, density[frame], levels=25, colors='black', linewidths=0.5, alpha=0.7, vmin=np.min(density[frame]), vmax=np.max(density[frame]))
        ax.set_title(f'{titleName}: Density Field at time {solutionTime[frame]:.4f}', fontsize=16)
        ax.set_xlabel('x')
        ax.set_ylabel('y')
        if showOrigin:
            ax.axvline(x=0, color='black', linewidth=0.5)
            ax.axhline(y=0, color='black', linewidth=0.5)
        ax.set_aspect('equal')
        
        return []

    anim = FuncAnimation(fig, update, frames=len(solutionTime), interval=100, blit=True)

    print(f"Animation created. \t\t\t\tSaving to {animationFile} with fps=60 and dpi=600")
    anim.save(f'{animationFile}', fps=60, dpi=600)