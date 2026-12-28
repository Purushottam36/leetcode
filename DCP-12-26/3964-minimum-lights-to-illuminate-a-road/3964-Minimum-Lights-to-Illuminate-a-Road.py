class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        intervals = []
        
        # 1. Collect all intervals covered by existing bulbs
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                intervals.append((left, right))
                
        # If there are no existing bulbs, cover the whole road of length n
        if not intervals:
            return (n + 2) // 3
            
        # 2. Sort and merge overlapping or adjacent intervals
        intervals.sort()
        merged = []
        for start, end in intervals:
            if not merged or start > merged[-1][1] + 1:
                merged.append([start, end])
            else:
                merged[-1][1] = max(merged[-1][1], end)
                
        # 3. Count bulbs needed for each uncovered gap
        added_bulbs = 0
        curr = 0  # Tracks the leftmost uncovered position
        
        for start, end in merged:
            if start > curr:
                gap = start - curr
                added_bulbs += (gap + 2) // 3
            curr = end + 1
            
        # Check for any remaining uncovered positions at the end of the road
        if curr < n:
            gap = n - curr
            added_bulbs += (gap + 2) // 3
            
        return added_bulbs