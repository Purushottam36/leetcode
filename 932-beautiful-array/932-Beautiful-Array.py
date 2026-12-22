from typing import List

class Solution:
    def beautifulArray(self, n: int) -> List[int]:
        # Base case: a single element [1] is always beautiful
        res = [1]

        # Repeatedly build odd elements on the left and even elements on the right
        while len(res) < n:
            # Generate valid odd numbers (2*x - 1) and even numbers (2*x)
            odds = [2 * x - 1 for x in res if 2 * x - 1 <= n]
            evens = [2 * x for x in res if 2 * x <= n]
            res = odds + evens

        return res