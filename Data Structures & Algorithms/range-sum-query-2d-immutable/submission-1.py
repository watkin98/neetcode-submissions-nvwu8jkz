class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.prefixSums = []

        for i in range(len(matrix)):
            prefixRow = []
            total = 0
            for j in range(len(matrix[i])):
                total += matrix[i][j]
                prefixRow.append(total)
            self.prefixSums.append(prefixRow)

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        res = 0
        for i in range(row2 - row1 + 1):
            res += self.prefixSums[row1 + i][col2]

            if col1 > 0:
                res -= self.prefixSums[row1 + i][col1-1]
                
        return res


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)