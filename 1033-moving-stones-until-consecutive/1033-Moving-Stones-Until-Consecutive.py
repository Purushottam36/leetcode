class Solution:
    def numMovesStones(self, a: int, b: int, c: int) -> list[int]:
        # Sort the three stone positions so that x < y < z
        x, y, z = sorted([a, b, c])
        
        # Calculate empty spaces between adjacent stones
        gap1 = y - x - 1
        gap2 = z - y - 1
        
        # Maximum moves: fill one empty slot per move until consecutive
        max_moves = gap1 + gap2
        
        # Minimum moves:
        # 0 if already consecutive (both gaps are 0)
        if gap1 == 0 and gap2 == 0:
            min_moves = 0
        # 1 if two stones are adjacent (gap == 0) or separated by 1 slot (gap == 1)
        elif gap1 <= 1 or gap2 <= 1:
            min_moves = 1
        # 2 otherwise (move both outer stones directly next to y)
        else:
            min_moves = 2
            
        return [min_moves, max_moves]