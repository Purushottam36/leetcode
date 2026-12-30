"""
   This is the custom function interface.
   You should not implement it, or speculate about its implementation
   class CustomFunction:
       # Returns f(x, y) for any given positive integers x and y.
       # Note that f(x, y) is increasing with respect to both x and y.
       # i.e. f(x, y) < f(x + 1, y), f(x, y) < f(x, y + 1)
       def f(self, x, y):
  
"""

class Solution:
    def findSolution(self, customfunction: 'CustomFunction', z: int) -> list[list[int]]:
        result = []
        # Start with the smallest x and largest possible y
        x, y = 1, 1000
        
        # Traverse within the valid bounds [1, 1000]
        while x <= 1000 and y >= 1:
            val = customfunction.f(x, y)
            
            if val == z:
                # Found a valid pair; store it and move both pointers
                result.append([x, y])
                x += 1
                y -= 1
            elif val < z:
                # Current value is too small; increase x to get a larger output
                x += 1
            else:
                # Current value is too large; decrease y to get a smaller output
                y -= 1
                
        return result