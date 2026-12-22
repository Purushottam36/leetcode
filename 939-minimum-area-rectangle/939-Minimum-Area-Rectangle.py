from typing import List

class Solution:
    def minAreaRect(self, points: List[List[int]]) -> int:
        # Store all points as (x, y) tuples in a set for O(1) lookup
        point_set = {(x, y) for x, y in points}
        min_area = float('inf')
        n = len(points)

        # Iterate over all pairs of points as opposite diagonal corners
        for i in range(n):
            x1, y1 = points[i]
            for j in range(i + 1, n):
                x2, y2 = points[j]

                # Points on the same horizontal or vertical line cannot form a diagonal
                if x1 == x2 or y1 == y2:
                    continue

                # Skip calculation if this pair's area is already >= min_area
                area = abs(x1 - x2) * abs(y1 - y2)
                if area >= min_area:
                    continue

                # Check if the remaining two corners exist
                if (x1, y2) in point_set and (x2, y1) in point_set:
                    min_area = area

        return 0 if min_area == float('inf') else min_area