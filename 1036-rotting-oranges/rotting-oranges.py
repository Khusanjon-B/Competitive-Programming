class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        
        clean = 0
        rotten = []

        width = len(grid[0])
        height = len(grid)
        for r in range(height):
            for c in range(width):
                if grid[r][c] == 2:
                    rotten.append([r, c])
                if grid[r][c] == 1:
                    clean += 1
        
        if clean == 0:
            return 0
        
        if len(rotten) == 0:
            return -1

        clock = 0

        while clean > 0:
            clock += 1
            newRot = []
            # each o contains [r, c]
            for o in rotten:
                
                r = o[0]
                c = o[1]
                if o[0] > 0:
                    if grid[r - 1][c] == 1:
                        clean -= 1
                        grid[r - 1][c] = 2
                        newRot.append([r-1, c])
                if o[0] < height - 1:
                    if grid[r + 1][c] == 1:
                        clean -= 1
                        grid[r + 1][c] = 2
                        newRot.append([r+1, c])
                if o[1] > 0:
                    if grid[r][c-1] == 1:
                        clean -= 1
                        grid[r][c-1] = 2
                        newRot.append([r, c-1])
                if o[1] < width - 1:
                    if grid[r][c+1] == 1:
                        clean -= 1
                        grid[r][c+1] = 2
                        newRot.append([r, c+1])

                if clean == 0:
                    break
            if not newRot:
                return -1
            rotten = newRot
    
        return clock
        
        

