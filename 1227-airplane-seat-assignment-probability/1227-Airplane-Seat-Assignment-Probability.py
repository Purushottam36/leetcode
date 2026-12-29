class Solution:
    def nthPersonGetsNthSeat(self, n: int) -> float:
        # For n = 1, the only passenger gets their seat (1.0).
        # For n >= 2, symmetry between seat 1 and seat n guarantees a 0.5 probability.
        return 1.0 if n == 1 else 0.5