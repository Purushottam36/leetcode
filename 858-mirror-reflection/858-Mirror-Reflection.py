import math

class Solution:
    def mirrorReflection(self, p: int, q: int) -> int:
        g = math.gcd(p, q)
        p //= g  # n: horizontal room crossings
        q //= g  # m: vertical room crossings
        
        # If horizontal crossings (p) is even, it lands on the left wall -> 2
        if p % 2 == 0:
            return 2
        
        # Otherwise it's on the right wall , Vertical crossings (q) even -> bottom-right (0), odd -> top-right (1)
        return 0 if q % 2 == 0 else 1