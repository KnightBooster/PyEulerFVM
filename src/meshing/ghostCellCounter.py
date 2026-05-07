from reconstruction import reconstructionSchemes
from numericalFlux import fluxSchemes
from filtering import filterTypes

def determineGhostCellsCount(solverConfig):
    reconstructionMethod = solverConfig['reconstructionMethod']
    filterType = solverConfig['filter']['type']
    numericalFluxScheme = solverConfig['numericalFluxScheme']
    
    reconNG = reconstructionSchemes[reconstructionMethod]['ghostCellCount']
    filterNG = filterTypes[filterType]['ghostCellCount']
    fluxNG = fluxSchemes[numericalFluxScheme]['ghostCellCount']
    
    ghostCellCount = max(reconNG, filterNG, fluxNG)
    return ghostCellCount