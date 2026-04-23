import numpy as np

class UniformGrid2D:
    def __init__(self, domain, physicalCellCount, ghostCellCount):
        self.domainX = domain['x']
        self.domainY = domain['y']

        self.physicalCellCountX = physicalCellCount[0]
        self.physicalCellCountY = physicalCellCount[1]
        
        self.ghostCellCount = ghostCellCount
        
        self.createGrid()
        self.totalCells = self.countTotalCells()
        
    def createGrid(self):
        self.cellWidthX = (self.domainX[1] - self.domainX[0]) / self.physicalCellCountX
        self.cellWidthY = (self.domainY[1] - self.domainY[0]) / self.physicalCellCountY
        
        self.effectiveCellCountX = self.physicalCellCountX + (2 * self.ghostCellCount)
        self.effectiveCellCountY = self.physicalCellCountY + (2 * self.ghostCellCount)
        
        self.cellCentresX = np.linspace(
            self.domainX[0] - (self.ghostCellCount * self.cellWidthX) + (0.5 * self.cellWidthX),
            self.domainX[1] + (self.ghostCellCount * self.cellWidthX) - (0.5 * self.cellWidthX),
            self.effectiveCellCountX
        )
        
        self.cellCentresY = np.linspace(
            self.domainY[0] - (self.ghostCellCount * self.cellWidthY) + (0.5 * self.cellWidthY),
            self.domainY[1] + (self.ghostCellCount * self.cellWidthY) - (0.5 * self.cellWidthY),
            self.effectiveCellCountY
        )
        
        self.meshGrid = np.meshgrid(self.cellCentresX, self.cellCentresY, indexing='ij')
        
        physicalCellIndicesX = np.arange(self.ghostCellCount, self.ghostCellCount + self.physicalCellCountX)
        physicalCellIndicesY = np.arange(self.ghostCellCount, self.ghostCellCount + self.physicalCellCountY)
        
        self.physicalCellMask = np.ix_(physicalCellIndicesX, physicalCellIndicesY)

    def countTotalCells(self):
        totalCells = (self.effectiveCellCountX * self.effectiveCellCountY) - (4 * (self.ghostCellCount ** 2))
        return totalCells