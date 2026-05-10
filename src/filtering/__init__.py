from .sixthOrderCompact import sixthOrderCompactFilter
from .threePointSmoothing import threePointSmoothingFilter

filterTypes = {
    'SixthOrderCompact': {
        'function': sixthOrderCompactFilter,
        'displayName': 'Sixth-Order Compact',
        'ghostCellCount': 3
    },
    'ThreePointSmoothing': {
        'function': threePointSmoothingFilter,
        'displayName': 'Three-Point Smoothing',
        'ghostCellCount': 1
    },
    'None': {
        'function': lambda solution, ghostCellCount, variables: solution,  # Identity function
        'displayName': 'None',
        'ghostCellCount': 0
    },
}

def applyFilter(filterConfig, solution, ghostCellCount):
    variables = filterConfig.get('variables', ['rho', 'u', 'v', 'p'])  # Default to all variables if not specified
    if filterConfig['type'] in filterTypes:
        return filterTypes[filterConfig['type']]['function'](solution, ghostCellCount, variables) * filterConfig['factor']
    else:
        raise ValueError("Unknown filter type")