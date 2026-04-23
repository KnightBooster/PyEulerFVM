import matplotlib.pyplot as plt
from physics.conversions import convertConservativeToPrimitive

def plotSolution(solution, time, grid, testCaseConfig, isConservative=True, rows=2, cols=2):
    currentTime = time
    fig, ax = plt.subplots(nrows=rows, ncols=cols, figsize=(15, 10), squeeze=False)
    
    if isConservative:
        titles = ['Density', 'Momentum X', 'Momentum Y', 'Total Energy']
    else:
        titles = ['Density', 'Velocity X', 'Velocity Y', 'Pressure']
        solution = convertConservativeToPrimitive(solution, testCaseConfig['physicsConfig']['gamma'])

    X, Y = grid.meshGrid
    for row in range(rows):
        for col in range(cols):
            i = row * cols + col
            ax[row, col].contourf(X, Y, solution[i], levels=50, cmap='plasma')
            plt.colorbar(ax[row, col].collections[0], ax=ax[row, col], label=titles[i])
            ax[row, col].set_title(f'{titles[i]} Field for {testCaseConfig["caseName"]} at time {currentTime:.4f}')
            ax[row, col].set_xlabel('x')
            ax[row, col].set_ylabel('y')
            ax[row, col].set_aspect('equal')
    plt.tight_layout()
    
    plt.show()