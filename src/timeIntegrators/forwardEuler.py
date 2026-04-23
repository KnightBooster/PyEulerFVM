# Explicit Forward Euler Scheme
def applyforwardEuler(solution, timeStep, residualFunction):
    residuals = residualFunction(solution)
    solution = solution - (timeStep * residuals)

    return solution
