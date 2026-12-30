class Solution:
    def minimumSwap(self, s1: str, s2: str) -> int:
        xy = 0  # Count of ('x', 'y') mismatches
        yx = 0  # Count of ('y', 'x') mismatches
        
        for c1, c2 in zip(s1, s2):
            if c1 == 'x' and c2 == 'y':
                xy += 1
            elif c1 == 'y' and c2 == 'x':
                yx += 1
                
        # If total mismatches are odd, it's impossible to pair them all
        if (xy + yx) % 2 != 0:
            return -1
            
        # Each pair of identical mismatches takes 1 swap (xy // 2 + yx // 2),If there is 1 leftover 'xy' and 1 leftover 'yx', they take 2 swaps
        return (xy // 2) + (yx // 2) + (2 if xy % 2 == 1 else 0)