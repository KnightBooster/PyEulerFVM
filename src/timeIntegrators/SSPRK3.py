# Strong Stability Preserving Runge-Kutta 3rd Order (SSP-RK3) Scheme. Shu & Osher (1988)
def applySSPRK3(solution, timeStep, residualFunction, filterFunction):
    # Stage 0
    stage0 = solution.copy()
    
    # Stage 1
    residuals = residualFunction(stage0)
    stage1 = stage0 - (timeStep * residuals)
    if filterFunction is not None:
        stage1 = filterFunction(stage1)

    # Stage 2
    residuals = residualFunction(stage1)
    stage2 = ((3/4) * stage0) + ((1/4) * stage1) - ((1/4) * timeStep * residuals)
    if filterFunction is not None:
        stage2 = filterFunction(stage2)

    # Stage 3
    residuals = residualFunction(stage2)
    solution = ((1/3) * stage0) + ((2/3) * stage2) - ((2/3) * timeStep * residuals)
    if filterFunction is not None:
        solution = filterFunction(solution)
    
    return solution
