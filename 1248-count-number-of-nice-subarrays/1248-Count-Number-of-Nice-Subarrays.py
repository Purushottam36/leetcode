class Solution:
    def numberOfSubarrays(self, nums: list[int], k: int) -> int:
        # Helper function to count subarrays with AT MOST 'goal' odd numbers
        def atMost(goal: int) -> int:
            if goal < 0:
                return 0
            
            left = 0
            odd_count = 0
            total_subarrays = 0
            
            # Expand the window by moving the right pointer
            for right in range(len(nums)):
                # Increment odd_count if the current number is odd
                odd_count += nums[right] % 2
                
                # Shrink the window from the left until odd_count <= goal
                while odd_count > goal:
                    odd_count -= nums[left] % 2
                    left += 1
                
                # All subarrays ending at 'right' and starting between 'left' and 'right' are valid
                total_subarrays += (right - left + 1)
                
            return total_subarrays

        # Exactly k = atMost(k) - atMost(k - 1)
        return atMost(k) - atMost(k - 1)