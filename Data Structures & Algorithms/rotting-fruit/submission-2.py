class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid) - 1, len(grid[0]) - 1
        time, fresh = 0, 0
        q = []

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1:
                    fresh += 1
                if grid[r][c] == 2:
                    q.append((r, c))

        directions = [[1, 0], [0, 1], [-1, 0], [0, -1]]
        while q and fresh > 0:
            length = len(q)
            for _ in range(length):
                r, c = q.pop(0)
                
                for x, y in directions:
                    row, col = r + x, c + y
                    if row >= 0 and col >= 0 and row <= rows and col <= cols and grid[row][col] == 1:
                        grid[row][col] = 2
                        q.append((row, col))
                        fresh -= 1

            time += 1

        return time if fresh == 0 else -1