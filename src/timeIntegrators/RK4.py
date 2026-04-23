def applyRK4(solution, timeStep, residualFunction):
	# Stage 0
	stage0 = solution.copy()

	# Stage 1
	k1 = residualFunction(stage0)
	stage1 = stage0 - (0.5 * timeStep * k1)

	# Stage 2
	k2 = residualFunction(stage1)
	stage2 = stage0 - (0.5 * timeStep * k2)

	# Stage 3
	k3 = residualFunction(stage2)
	stage3 = stage0 - (timeStep * k3)

	# Stage 4
	k4 = residualFunction(stage3)
	updatedSolution = stage0 - (timeStep / 6) * (k1 + (2 * k2) + (2 * k3) + k4)

	return updatedSolution
