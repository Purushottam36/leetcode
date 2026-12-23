class Solution:
    def powerfulIntegers(self, x: int, y: int, bound: int) -> list[int]:
        # Use a set to store unique powerful integers and avoid duplicates
        powerful = set()
        
        # Start with x^0 = 1
        pow_x = 1
        
        # Iterate through powers of x as long as x^i does not exceed bound
        while pow_x <= bound:
            # Start with y^0 = 1 for each power of x
            pow_y = 1
            
            # Iterate through powers of y while the sum x^i + y^j is within bound
            while pow_x + pow_y <= bound:
                # Record the valid powerful integer
                powerful.add(pow_x + pow_y)
                
                # Edge case: 1^j is always 1, so break to avoid an infinite loop
                if y == 1:
                    break
                
                # Advance to the next power of y (y^(j+1))
                pow_y *= y
            
            # Edge case: 1^i is always 1, so break to avoid an infinite loop
            if x == 1:
                break
            
            # Advance to the next power of x (x^(i+1))
            pow_x *= x
            
        # Convert the set of unique results into a list as required
        return list(powerful)