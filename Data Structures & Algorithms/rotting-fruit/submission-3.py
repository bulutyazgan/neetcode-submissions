class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        rows, cols = len(grid), len(grid[0])
        visit = set()
        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]

        q = deque()
        fresh = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    fresh += 1
                elif grid[r][c] == 2:
                    visit.add((r, c))
                    q.append((r, c))
        

        time = 0
        while fresh > 0 and q:
            for _ in range(len(q)):
                r, c = q.popleft()
                grid[r][c] = 2

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if (nr < 0 or nr == rows or nc < 0 or nc == cols
                     or (nr, nc) in visit or grid[nr][nc] == 0):
                        continue
                    visit.add((nr, nc))
                    q.append((nr, nc))
                    fresh -= 1
            
            time += 1

        return time if fresh == 0 else -1
