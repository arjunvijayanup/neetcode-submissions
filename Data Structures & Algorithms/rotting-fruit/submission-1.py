class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        visited = set()
        q = deque()
        fresh = 0

        def addRot(r, c): 
            if (r < 0 or c < 0 or
                r == ROWS or c == COLS or
                (r, c) in visited or
                grid[r][c] == 0 or
                grid[r][c] == 2):

                return
            nonlocal fresh
            visited.add((r, c))
            q.append([r, c])
            fresh -= 1

        # Find rotten fruit and add to queue and visited
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    visited.add((r, c))
                    q.append([r, c])
                if grid[r][c] == 1:
                    fresh += 1

        if fresh == 0: return 0

        mins = 0
        while q and fresh > 0:
            for i in range(len(q)):
                r, c = q.popleft()
                grid[r][c] = 2
                addRot(r + 1, c)
                addRot(r - 1, c)
                addRot(r, c + 1)
                addRot(r, c - 1)
            
            mins += 1
        
        return mins if fresh == 0 else -1
    


