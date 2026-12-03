class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])

        def dfs(r: int, c: int) -> int:
            grid[r][c] = 0
            area = 1
            if r + 1 < rows and grid[r + 1][c] == 1:
                area += dfs(r + 1, c)
            if r - 1 >= 0 and grid[r - 1][c] == 1:
                area += dfs(r - 1, c)
            if c + 1 < cols and grid[r][c + 1] == 1:
                area += dfs(r, c + 1)
            if c - 1 >= 0 and grid[r][c - 1] == 1:
                area += dfs(r, c - 1)
            return area

        res = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    area = dfs(r, c)
                    if area > res:
                        res = area
        return res
