from functools import cache
import math

class Solution:
    def soupServings(self, n: int) -> float:
        # For n >= 4800, the probability is within 10^-5 of 1.0
        if n >= 4800:
            return 1.0
        
        # Scale down by 25 mL (round up) to reduce state space
        m = math.ceil(n / 25)
        
        @cache
        def dp(a: int, b: int) -> float:
            # Base cases when one or both soups run out
            if a <= 0 and b <= 0:
                return 0.5
            if a <= 0:
                return 1.0
            if b <= 0:
                return 0.0
            
            # Average probability over the 4 equally likely serving operations
            return 0.25 * (
                dp(a - 4, b) +
                dp(a - 3, b - 1) +
                dp(a - 2, b - 2) +
                dp(a - 1, b - 3)
            )
            
        return dp(m, m)