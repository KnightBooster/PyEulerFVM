def solveByTDMA(a, b, c, d):
    """
    Solves the tridiagonal system of equations Ax = d, where A is a tridiagonal matrix with sub-diagonal a, main diagonal b, and super-diagonal c. 
    The input vectors a, b, c, and d are of length n, where n is the number of equations. 
    The output is the solution vector x of length n.
    """
    n = len(d)
    
    # Forward elimination
    for i in range(1, n):
        w = a[i] / b[i-1]
        b[i] = b[i] - w * c[i-1]
        d[i] = d[i] - w * d[i-1]
    
    # Back substitution
    x = [0] * n
    x[-1] = d[-1] / b[-1]
    
    for i in range(n-2, -1, -1):
        x[i] = (d[i] - c[i] * x[i+1]) / b[i]
    
    return x