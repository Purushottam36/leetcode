class Solution:
    def appealSum(self, s: str) -> int:
        # Store the last seen index for each of the 26 lowercase letters
        last_seen = [-1] * 26
        total_appeal = 0
        n = len(s)
        
        for i, char in enumerate(s):
            char_idx = ord(char) - ord('a')
            prev = last_seen[char_idx]
            
            # Add the number of substrings where s[i] is the first occurrence
            total_appeal += (i - prev) * (n - i)
            
            # Update the last seen position of the current character
            last_seen[char_idx] = i
            
        return total_appeal