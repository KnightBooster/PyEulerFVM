import numpy as np
import h5py
import matplotlib.pyplot as plt

from fileHandling.fileFinder import findFileFromConfig

def visualizeTGVortex(solverConfig, fileIOConfig, iterationIndex=-1):
    plotDensity(solverConfig, fileIOConfig, iterationIndex)
    plotMetrics(solverConfig, fileIOConfig)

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

    colouredContour = ax.contourf(X, Y, density[iterationIndex], levels=100, cmap='plasma')
    # ax.contour(X, Y, density[iterationIndex], levels=25, colors='black', linewidths=0.5, alpha=0.7, vmin=np.min(density[iterationIndex]), vmax=np.max(density[iterationIndex]))
    
    # Horizontal Colorbar
    cbar = plt.colorbar(colouredContour, orientation='vertical', pad=0.1)
    cbar.set_label('Density')
    
    ax.set_title(f'Solution Time: {solutionTime[iterationIndex]:.4f}', fontsize=16)
    ax.set_xlabel('x')
    ax.set_ylabel('y')
    ax.axvline(x=np.pi, color='black', linewidth=0.5, linestyle='--')
    ax.axhline(y=np.pi, color='black', linewidth=0.5, linestyle='--')
    
    ax.set_aspect('equal')
    plt.tight_layout()
    
    plotFileDir = findFileFromConfig(solverConfig, fileIOConfig, 'visualization')[0]
    plotFile = plotFileDir + f'density_t={solutionTime[iterationIndex]:.4f}s.png'
    
    print(f"Density plot created for iteration {iterationIndex}. Saving to {plotFile} with dpi=300")
    plt.savefig(f'{plotFile}', dpi=300)
    plt.close()
    
def plotMetrics(solverConfig, fileIOConfig):
    _, dataFile, _ = findFileFromConfig(solverConfig, fileIOConfig, 'solutionData')

    file = h5py.File(dataFile, 'r')
    
    deltaX, deltaY = file.attrs['cellWidth']
    gamma = file.attrs['gamma']

    rho = file['rho'][:, :, :]
    u = file['rhoU'][:, :, :] / rho
    v = file['rhoV'][:, :, :] / rho
    rho_E = file['rhoE'][:, :, :]

    ke = 0.5 * (u**2 + v**2)
    p = (rho_E - ke) * (gamma - 1)
    rho_s = rho * (p / (rho**gamma))    
    
    totalKE = ke.sum(axis=(1, 2)) * deltaX * deltaY
    totalKE /= totalKE[0]
    
    total_rho_s = rho_s.sum(axis=(1, 2)) * deltaX * deltaY
    total_rho_s /= total_rho_s[0]

    delta_total_rho_s = total_rho_s[1: ] - total_rho_s[:-1]
    
    testCaseConfig = solverConfig['testCaseConfig']
    machNumber = testCaseConfig['parameters']['initialMachNumber']

    timeValuesND = file['time'][:, 1] * machNumber

    fig, ax = plt.subplots(1, 2, figsize=(12, 5))

    ax[0].plot(timeValuesND, totalKE)
    ax[0].set_title('Normalized Total Kinetic Energy vs Time', fontsize=16)
    ax[0].set_xlabel('Nondimensional Time', fontsize=14)
    ax[0].set_ylabel('Normalized Total Kinetic Energy', fontsize=14)
    ax[0].grid()

    ax[1].plot(timeValuesND[1:], delta_total_rho_s)
    ax[1].set_title('Normalized Total Entropy Change vs Time', fontsize=16)
    ax[1].set_xlabel('Nondimensional Time', fontsize=14)
    ax[1].set_ylabel('Normalized Total Entropy Change', fontsize=14)
    ax[1].grid()

    plt.tight_layout()
    
    plotFileDir = findFileFromConfig(solverConfig, fileIOConfig, 'visualization')[0]
    
    plotFile = plotFileDir + f'metrics.png'
    
    print(f"Metrics plot created. Saving to {plotFile} with dpi=300")
    plt.savefig(f'{plotFile}', dpi=300)
    plt.close()
    