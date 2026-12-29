import math

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        # Precompute pairwise and triple LCMs
        ab = math.lcm(a, b)
        bc = math.lcm(b, c)
        ac = math.lcm(a, c)
        abc = math.lcm(ab, c)

        # Binary search in the guaranteed result range [1, 2 * 10^9]
        left, right = 1, 2 * 10**9

        while left < right:
            mid = (left + right) // 2

            # Principle of Inclusion-Exclusion to count ugly numbers <= mid
            count = (
                (mid // a) + (mid // b) + (mid // c)
                - (mid // ab) - (mid // bc) - (mid // ac)
                + (mid // abc)
            )

            if count < n:
                # Too few ugly numbers; move left boundary up
                left = mid + 1
            else:
                # Sufficient ugly numbers; narrow down to the smallest valid number
                right = mid

        return left