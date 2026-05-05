from .tdma import solveByTDMA

matrixSolverTypes = {
    'TDMA': solveByTDMA
}

def solveMatrix(solverType, parameters):
    if solverType in matrixSolverTypes:
        return matrixSolverTypes[solverType](**parameters)
    else:
        raise ValueError(f"Unknown matrix solver type: {solverType}")