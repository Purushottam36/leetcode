class Solution:
    def clumsy(self, n: int) -> int:
        # Base cases where k - 2 <= 2 breaks the floor simplification
        if n <= 2:
            return n
        if n <= 4:
            return n + 3  # n=3 -> 6, n=4 -> 7
        
        # For n >= 5, middle terms telescope to 0, leaving a fixed offset based on n % 4
        rem = n % 4
        if rem == 0:
            return n + 1
        elif rem == 1 or rem == 2:
            return n + 2
        else:  # rem == 3
            return n - 1