from .sixthOrderCompact import sixthOrderCompactFilter
from .threePointSmoothing import threePointSmoothingFilter

filterTypes = {
    'sixthOrderCompact': {
        'function': sixthOrderCompactFilter,
        'ghostCellCount': 3
    },
    'threePointSmoothing': {
        'function': threePointSmoothingFilter,
        'ghostCellCount': 1
    },
    'None': {
        'function': lambda solution, ghostCellCount: solution,
        'ghostCellCount': 0
    },
}

def applyFilter(filterType, solution, ghostCellCount):
    if filterType in filterTypes:
        return filterTypes[filterType]['function'](solution, ghostCellCount)
    else:
        raise ValueError("Unknown filter type")