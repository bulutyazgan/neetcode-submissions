class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        visited = set()
        rows, cols = len(grid), len(grid[0])
        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]

        def dfs(r, c):
            if (r < 0 or r == rows or c < 0 or c == cols or
                grid[r][c] == 0 or (r, c) in visited):
                return 0
            visited.add((r, c))
            return (1 + sum(dfs(r + dr, c + dc) for dr, dc in directions))



        res = 0
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 1 and (rows, cols) not in visited:
                    area = dfs(row, col)
                    res = max(area, res)
        return res