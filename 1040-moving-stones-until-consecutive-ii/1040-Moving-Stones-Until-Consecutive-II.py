from typing import List

class Solution:
    def numMovesStonesII(self, stones: List[int]) -> List[int]:
        # Sort stone positions in ascending order
        stones.sort()
        n = len(stones)
        
        # --- 1. Calculate Maximum Moves ---
        # Option A: Move leftmost stone first, losing the gap between stones[0] and stones[1]
        move_left_first = stones[n - 1] - stones[1] - n + 2
        # Option B: Move rightmost stone first, losing the gap between stones[n-2] and stones[n-1]
        move_right_first = stones[n - 2] - stones[0] - n + 2
        max_moves = max(move_left_first, move_right_first)
        
        # --- 2. Calculate Minimum Moves (Sliding Window) ---
        min_moves = n
        left = 0
        
        for right in range(n):
            # Shrink the window from the left if the span exceeds n positions
            while stones[right] - stones[left] + 1 > n:
                left += 1
            
            # Count how many stones are currently inside this window of length <= n
            stones_in_window = right - left + 1
            
            # Edge case: n - 1 stones are consecutive with 0 gaps inside the window,
            # leaving 1 isolated stone outside (requires 2 moves instead of 1)
            if stones_in_window == n - 1 and stones[right] - stones[left] + 1 == n - 1:
                min_moves = min(min_moves, 2)
            else:
                # Otherwise, we just fill the remaining empty slots in the n-length window
                min_moves = min(min_moves, n - stones_in_window)
                
        return [min_moves, max_moves]