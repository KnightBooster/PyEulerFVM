from reconstruction import reconstructionSchemes
from numericalFlux import fluxSchemes

def determineGhostCellsCount(solverConfig):
    reconstructionMethod = solverConfig['reconstructionMethod']
    filterType = solverConfig['filterType']
    numericalFluxScheme = solverConfig['numericalFluxScheme']
    
    filterGhostCells = {
        "None": 0,
        "sixthOrderCompact": 2,
        'threePointSmoothing': 1,
    }

    reconNG = reconstructionSchemes[reconstructionMethod]['ghostCellCount']
    filterNG = filterGhostCells[filterType]
    fluxNG = fluxSchemes[numericalFluxScheme]['ghostCellCount']
    
    ghostCellCount = max(reconNG, filterNG, fluxNG)
    return ghostCellCount