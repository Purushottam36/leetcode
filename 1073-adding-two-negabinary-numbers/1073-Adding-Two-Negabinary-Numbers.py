class Solution:
    def addNegabinary(self, arr1: list[int], arr2: list[int]) -> list[int]:
        # Initialize pointers at the least significant bit (rightmost end) of both arrays
        i, j = len(arr1) - 1, len(arr2) - 1
        carry = 0
        res = []
        
        # Continue adding while there are digits left in either array or a non-zero carry
        while i >= 0 or j >= 0 or carry != 0:
            total = carry
            
            # Add digit from arr1 if available, then move pointer left
            if i >= 0:
                total += arr1[i]
                i -= 1
                
            # Add digit from arr2 if available, then move pointer left
            if j >= 0:
                total += arr2[j]
                j -= 1
                
            # Extract the remainder bit (0 or 1) for the current base -2 position
            res.append(total & 1)
            
            # Compute the carry to the next position to the left
            carry = -(total >> 1)
            
        # Remove trailing zeros in `res` (which become leading zeros once reversed), while ensuring a single [0] is preserved if the final sum is zero
        while len(res) > 1 and res[-1] == 0:
            res.pop()
            
        # Reverse the result so the most significant bit is first
        return res[::-1]