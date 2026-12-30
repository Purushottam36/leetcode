class Solution:
    def circularPermutation(self, n: int, start: int) -> list[int]:
        result = []
        
        # Iterate through all 2^n numbers using bit shift (1 << n)
        for i in range(1 << n):
            # Generate the ith Gray Code: i ^ (i >> 1) , XOR with 'start' so the sequence begins at 'start' while keeping 1-bit steps
            val = start ^ i ^ (i >> 1)
            result.append(val)
            
        return result