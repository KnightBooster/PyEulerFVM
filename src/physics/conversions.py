import numpy as np

# Conversion Functions (Primitive <--> Conservative)
def convertConservativeToPrimitive(conservedStates: np.ndarray, gamma: float = 1.4):
    """
        Convert conserved state variables to primitive state variables. Converts from conserved variables (density, momentum, total_energy) to primitive variables (density, velocity, pressure) using the relationship between total energy and internal energy.
        
        Parameters
        ----------
            conservedStates : np.ndarray
                Array of conserved state variables with shape (nVars, *nCells), where nVars is the number of variables in the conserved state (e.g., 4 for 2D Euler: [density, momentum_x, momentum_y, total_energy]) and nCells represents the shape of the grid (e.g., (nx, ny)). 
            gamma : float, optional
                Heat capacity ratio (specific heat at constant pressure / specific heat at constant volume). Default is 1.4 (for air).
        Returns
        -------
            np.ndarray
                Array of primitive state variables with same shape as input.
                primitiveStates[:, 0] is density,
                primitiveStates[:, 1:-1] is velocity components,
                primitiveStates[:, -1] is pressure.
        Notes
        -----
            The conversion uses the thermodynamic relation:
            pressure = (gamma - 1) * density * (specificEnergy - 0.5 * |velocity|^2)
            where specificEnergy = totalEnergy / density
    """

    density = conservedStates[0]
    momentum = conservedStates[1:-1]
    totalEnergy = conservedStates[-1]
    
    if np.any(conservedStates[0] <= 0):
        print(f"\nNon-positive density detected in conserved state during conversion (call from convertConservativeToPrimitive()). Minimum density value: {np.min(conservedStates[0])}")
        print("Clipping density to a small positive value to avoid numerical issues during conversion.")
        density = np.clip(density, 1e-8, None)
    
    velocity = momentum / density
    kineticEnergy = 0.5 * np.sum(velocity**2, axis=0)
    specificEnergy = totalEnergy / density
    pressure = (gamma - 1) * density * (specificEnergy - kineticEnergy)
    
    primitiveStates = np.zeros_like(conservedStates, dtype=np.float64)
    
    primitiveStates[0] = density
    primitiveStates[1:-1] = velocity
    primitiveStates[-1] = pressure

    return primitiveStates

def convertPrimitiveToConservative(primitiveStates: np.ndarray, gamma: float = 1.4):
    """
        The shape of primitiveStates is expected to be (nVars, *nCells), where nVars is the number of variables in the primitive state (e.g., 4 for 2D Euler: [density, velocity_x, velocity_y, pressure]) and nCells represents the shape of the grid (e.g., (nx, ny)). The function will convert each cell's primitive state to its corresponding conserved state.
    """
    
    density = primitiveStates[0]
    velocity = primitiveStates[1:-1]
    pressure = primitiveStates[-1]
    
    if np.any(primitiveStates[0] <= 0):
        print(f"\nNon-positive density detected in primitive state during conversion (call from convertPrimitiveToConservative()). Minimum density value: {np.min(primitiveStates[0])}")
        print("Clipping density to a small positive value to avoid numerical issues during conversion.")
        density = np.clip(density, 1e-8, None)
    
    conservedStates = np.zeros_like(primitiveStates, dtype=np.float64)

    specificEnergy = pressure / (density * (gamma - 1)) + 0.5 * np.sum(velocity**2, axis=0)
    
    conservedStates[0] = density
    conservedStates[1:-1] = density * velocity
    conservedStates[-1] = density * specificEnergy

    return conservedStates