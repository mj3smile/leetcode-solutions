class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        visited = set()

        def markVisited(r, c):
            if r < 0 or r >= ROWS or c < 0 or c >= COLS or grid[r][c] == "0" or (r, c) in visited:
                return
            
            visited.add((r, c))
            for nr, nc in [[0, 1], [0, -1], [1, 0], [-1, 0]]:
                markVisited(r + nr, c + nc)
        
        result = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1" and (r, c) not in visited:
                    result += 1
                    markVisited(r, c)
        
        return result
            