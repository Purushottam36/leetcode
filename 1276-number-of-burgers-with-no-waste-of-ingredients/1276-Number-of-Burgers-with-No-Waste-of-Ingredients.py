class Solution:
    def numOfBurgers(self, tomatoSlices: int, cheeseSlices: int) -> list[int]:
        # Both burger types use an even number of tomato slices (4 and 2) and If tomatoSlices is odd, it is impossible to have 0 leftovers.
        if tomatoSlices % 2 != 0:
            return []
        
        # Solve the system of linear equations:
        jumbo = (tomatoSlices // 2) - cheeseSlices   # 4*jumbo + 2*small = tomatoSlices
        small = cheeseSlices - jumbo    # 1*jumbo + 1*small = cheeseSlices
        
        # Ensure we don't have a negative count for either burger type
        if jumbo < 0 or small < 0:
            return []
            
        return [jumbo, small]