class Solution:
    def baseNeg2(self, n: int) -> str:
        # Edge case: 0 in any base is "0"
        if n == 0:
            return "0"
        
        bits = []
        while n != 0:
            # Extract the least significant bit (always 0 or 1, even when n < 0)
            rem = n & 1
            bits.append(str(rem))
            
            # Subtract rem to make n even, then divide by -2 (same as -(n >> 1))
            n = -(n >> 1)
        
        # Bits were collected from least to most significant, so reverse them
        return "".join(reversed(bits))