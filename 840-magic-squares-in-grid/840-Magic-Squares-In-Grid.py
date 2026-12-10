from typing import List

class Solution:
    def numMagicSquaresInside(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        if rows < 3 or cols < 3:
            return 0
        
        target_set = {1, 2, 3, 4, 5, 6, 7, 8, 9}
        
        def is_magic(r: int, c: int) -> bool:
            # 1. Center must be 5
            if grid[r + 1][c + 1] != 5:
                return False
            
            # 2. Must contain all distinct digits from 1 to 9
            nums = {
                grid[i][j]
                for i in range(r, r + 3)
                for j in range(c, c + 3)
            }
            if nums != target_set:
                return False
            
            # 3. Check rows, columns, and diagonals sum to 15
            for i in range(3):
                if sum(grid[r + i][c : c + 3]) != 15:
                    return False
                if grid[r][c + i] + grid[r + 1][c + i] + grid[r + 2][c + i] != 15:
                    return False
                    
            if grid[r][c] + grid[r + 1][c + 1] + grid[r + 2][c + 2] != 15:
                return False
            if grid[r][c + 2] + grid[r + 1][c + 1] + grid[r + 2][c] != 15:
                return False
                
            return True

        count = 0
        for r in range(rows - 2):
            for c in range(cols - 2):
                if is_magic(r, c):
                    count += 1
                    
        return count