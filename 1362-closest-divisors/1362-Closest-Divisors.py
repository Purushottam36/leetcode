import math

class Solution:
    def closestDivisors(self, num: int) -> list[int]:
        # Helper function to find the closest divisor pair for a given target
        def get_closest_pair(target: int) -> list[int]:
            # Start from the square root and work downwards to 1. The first divisor found is guaranteed to be closest to the square root.
            for i in range(math.isqrt(target), 0, -1):
                if target % i == 0:
                    return [i, target // i]
            return [1, target]

        # Find the best pairs for both num + 1 and num + 2
        pair1 = get_closest_pair(num + 1)
        pair2 = get_closest_pair(num + 2)

        # Return the pair with the smaller absolute difference
        if abs(pair1[0] - pair1[1]) <= abs(pair2[0] - pair2[1]):
            return pair1
        return pair2