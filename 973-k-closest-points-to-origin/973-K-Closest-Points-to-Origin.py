from typing import List


class Solution:

  def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
    # Sort points in-place based on squared Euclidean distance (x^2 + y^2).
    # We skip the square root since relative ordering remains unchanged.
    points.sort(key=lambda p: p[0] ** 2 + p[1] ** 2)

    # Return the first k closest points
    return points[:k]