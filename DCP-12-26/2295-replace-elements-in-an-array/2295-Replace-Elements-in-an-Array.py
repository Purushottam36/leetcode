from typing import List

class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        # Map each number to its current index
        val_to_idx = {num: i for i, num in enumerate(nums)}
        
        for old_val, new_val in operations:
            # Find where old_val is located
            idx = val_to_idx[old_val]
            
            # Replace the value in the array
            nums[idx] = new_val
            
            # Update the index map
            val_to_idx[new_val] = idx
            del val_to_idx[old_val]
            
        return nums