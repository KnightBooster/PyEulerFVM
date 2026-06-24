# Explicit Forward Euler Scheme
def applyforwardEuler(solution, timeStep, residualFunction, filterFunction):
    residuals = residualFunction(solution)
    solution = solution - (timeStep * residuals)
    solution = filterFunction(solution)

    return solution
