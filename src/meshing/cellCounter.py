def computeCellCountXY(domain, cellCount, dimension):
    if dimension == '2D':
        domainX, domainY = domain['x'], domain['y']
        lengthX = domainX[1] - domainX[0]
        lengthY = domainY[1] - domainY[0]
        aspectRatio =  lengthX / lengthY
        
        if aspectRatio >= 1.0:
            cellCountX = cellCount
            cellCountY = int(cellCount / aspectRatio)
        else:
            cellCountY = cellCount
            cellCountX = int(cellCount * aspectRatio)
    
    elif dimension == '1D':
        cellCountX = cellCount
        cellCountY = 1
        
    return cellCountX, cellCountY