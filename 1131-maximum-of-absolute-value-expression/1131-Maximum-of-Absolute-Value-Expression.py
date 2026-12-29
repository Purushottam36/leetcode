class Solution:
    def maxAbsValExpr(self, arr1: list[int], arr2: list[int]) -> int:
        n = len(arr1)
        max_result = 0

        # The 4 unique sign combinations for (s1 * arr1[i] + s2 * arr2[i] + i)
        signs = [(1, 1), (1, -1), (-1, 1), (-1, -1)]

        for s1, s2 in signs:
            max_val = float('-inf')
            min_val = float('inf')

            for i in range(n):
                # Evaluate the expression at index i
                current = s1 * arr1[i] + s2 * arr2[i] + i
                
                # Update running max and min
                if current > max_val:
                    max_val = current
                if current < min_val:
                    min_val = current

            # Update the overall maximum difference
            max_result = max(max_result, max_val - min_val)

        return max_result