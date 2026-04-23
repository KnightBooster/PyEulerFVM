from .firstOrder import reconstructFirstOrder
from .muscl import reconstructMUSCL
from .fourthOrder import reconstructFourthOrder  

from .linearPolynomial import reconstructLinearPolynomial

from physics.conversions import convertConservativeToPrimitive, convertPrimitiveToConservative

from .slopeLimiters import minMod, vanLeer, superbee, mcLimiter, vanAlbada, noLimiting

reconstructionSchemes = {
    "FirstOrder": reconstructFirstOrder,
    "MUSCL": reconstructMUSCL,
    "FourthOrder": reconstructFourthOrder,
    "LinearPolynomial": reconstructLinearPolynomial
}

slopeLimiters = {
    "minMod": minMod,
    "vanLeer": vanLeer,
    "superbee": superbee,
    "mclimiter": mcLimiter,
    "vanAlbada": vanAlbada,
    "noLimiting": noLimiting
}

ghostCellCount = {
    "FirstOrder": 1,
    "MUSCL": 2,
    "FourthOrder": 2,
    "LinearPolynomial": 2
}

def applyReconstruction(method, solution, limiter=None, gamma=1.4):
    if method not in reconstructionSchemes:
        raise ValueError(f"Reconstruction method '{method}' not implemented")

    if limiter not in ['None', None]:
        if limiter not in slopeLimiters:
            raise ValueError(f"Slope limiter '{limiter}' not implemented")
        limiterFunction = slopeLimiters[limiter]
    else:
        limiterFunction = None
    
    solution = convertConservativeToPrimitive(solution, gamma)
    
    leftStateX, rightStateX, bottomStateY, topStateY = reconstructionSchemes[method](solution, limiterFunction)
    
    leftStateX = convertPrimitiveToConservative(leftStateX, gamma)
    rightStateX = convertPrimitiveToConservative(rightStateX, gamma)
    bottomStateY = convertPrimitiveToConservative(bottomStateY, gamma)
    topStateY = convertPrimitiveToConservative(topStateY, gamma)
    
    return leftStateX, rightStateX, bottomStateY, topStateY

def determineGhostCellsCount(reconstructionMethod):
    if reconstructionMethod not in ghostCellCount:
        raise ValueError(f"Reconstruction method '{reconstructionMethod}' not implemented")

    return ghostCellCount[reconstructionMethod]