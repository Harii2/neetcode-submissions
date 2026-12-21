from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        m = len(grid)
        n = len(grid[0])
        q = deque()
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    q.append((i, j))

        level = 0
        directions = [
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1)
        ]
        while q:     
            level += 1 
            for _ in range(len(q)):
                i,j= q.popleft()
                for di, dj in directions:
                    x = i + di 
                    y = j + dj 
                    if (
                        0 <= x < m and 
                        0 <= y < n and 
                        grid[x][y] != -1 and 
                        grid[x][y] == 2147483647
                        # grid[x][]
                    ):
                        grid[x][y] = level
                        q.append((x,y))

