from .sixthOrderCompact import sixthOrderCompactFilter
from .threePointSmoothing import threePointSmoothingFilter

filterTypes = {
    'sixthOrderCompact': sixthOrderCompactFilter,
    'threePointSmoothing': threePointSmoothingFilter,
}

def applyFilter(filterType, solution, ghostCellCount):
    if filterType in filterTypes:
        return filterTypes[filterType](solution, ghostCellCount)
    else:
        raise ValueError("Unknown filter type")