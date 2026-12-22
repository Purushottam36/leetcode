from typing import List

class Solution:
    def smallestRangeII(self, nums: List[int], k: int) -> int:
        # 1. Sort the array so smaller values are on the left and larger values are on the right
        nums.sort()

        # 2. Baseline score if every element moves in the same direction (+k or -k)
        ans = nums[-1] - nums[0]

        # 3. Test every split point 'i' where:
        #    - Left side (nums[0..i]) adds k
        #    - Right side (nums[i+1..n-1]) subtracts k
        for i in range(len(nums) - 1):
            # Highest possible value after shifting both halves
            high = max(nums[-1] - k, nums[i] + k)

            # Lowest possible value after shifting both halves
            low = min(nums[0] + k, nums[i + 1] - k)

            # Keep the smallest range found
            ans = min(ans, high - low)

        return ans