class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l, r = 0, len(matrix) * len(matrix[0]) - 1
        while l <= r:
            m = l + (r - l) // 2
            midValue = self.checkMatrix(matrix, m)
            if target < midValue:
                r = m - 1
            elif target > midValue:
                l = m + 1
            elif target == midValue:
                return True
        return False
        

    def checkMatrix(self, matrix, index):
        width = len(matrix[0])
        return matrix[index // width][index % width]