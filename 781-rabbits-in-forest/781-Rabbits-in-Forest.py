from collections import Counter

class Solution:
    def numRabbits(self, answers: list[int]) -> int:
        counts = Counter(answers)
        total_rabbits = 0
        
        for ans, freq in counts.items():
            group_size = ans + 1
            # Ceiling division: (freq + group_size - 1) // group_size
            groups = (freq + ans) // group_size
            total_rabbits += groups * group_size
            
        return total_rabbits