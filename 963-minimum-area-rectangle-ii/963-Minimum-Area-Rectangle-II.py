from collections import defaultdict
import math

class Solution:
    def minAreaFreeRect(self, points: list[list[int]]) -> float:
        n = len(points)
        # Map (sum_x, sum_y, dist_sq) -> list of point pairs forming that diagonal
        diagonals = defaultdict(list)
        
        for i in range(n):
            x1, y1 = points[i]
            for j in range(i + 1, n):
                x2, y2 = points[j]
                sum_x = x1 + x2
                sum_y = y1 + y2
                dist_sq = (x1 - x2) ** 2 + (y1 - y2) ** 2
                diagonals[(sum_x, sum_y, dist_sq)].append((i, j))
        
        min_area = float('inf')
        
        # Compare every pair of diagonals that share the same midpoint and length
        for pairs in diagonals.values():
            m = len(pairs)
            for a in range(m):
                p1, p2 = pairs[a]
                x1, y1 = points[p1]
                x2, y2 = points[p2]
                for b in range(a + 1, m):
                    p3, _ = pairs[b]
                    x3, y3 = points[p3]
                    
                    # Adjacent sides from p3 to p1 and p3 to p2
                    side1 = math.hypot(x1 - x3, y1 - y3)
                    side2 = math.hypot(x2 - x3, y2 - y3)
                    min_area = min(min_area, side1 * side2)
                    
        return min_area if min_area != float('inf') else 0.0