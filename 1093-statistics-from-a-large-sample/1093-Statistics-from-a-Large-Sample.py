class Solution:
    def sampleStats(self, count: list[int]) -> list[float]:
        minimum = -1
        maximum = -1
        total_sum = 0
        total_count = 0
        mode = 0
        max_freq = 0
        
        # First pass: find min, max, mode, total sum, and total number of elements
        for num, freq in enumerate(count):
            if freq > 0:
                # Set minimum on the very first non-zero frequency encountered
                if minimum == -1:
                    minimum = num
                # Continuously update maximum to the latest non-zero frequency
                maximum = num
                
                total_sum += num * freq
                total_count += freq
                
                # Update mode if current number has a higher frequency
                if freq > max_freq:
                    max_freq = freq
                    mode = num
                    
        mean = total_sum / total_count
        
        # Calculate 1-based target positions for the median
        # Works uniformly for both odd (left == right) and even (left + 1 == right) lengths
        left_target = (total_count + 1) // 2
        right_target = (total_count + 2) // 2
        
        left_val = -1
        right_val = -1
        prefix_count = 0
        
        # Second pass: use cumulative frequency to locate the middle element(s)
        for num, freq in enumerate(count):
            if freq > 0:
                prefix_count += freq
                
                # Record the left middle value the first time prefix_count reaches left_target
                if left_val == -1 and prefix_count >= left_target:
                    left_val = num
                    
                # Record the right middle value and stop once prefix_count reaches right_target
                if right_val == -1 and prefix_count >= right_target:
                    right_val = num
                    break
                    
        median = (left_val + right_val) / 2.0
        
        return [float(minimum), float(maximum), mean, median, float(mode)]