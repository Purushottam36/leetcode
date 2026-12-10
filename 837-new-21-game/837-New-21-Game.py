class Solution:
    def new21Game(self, n: int, k: int, maxPts: int) -> float:
        # Edge cases where Alice is guaranteed to finish with <= n points
        if k == 0 or n >= k - 1 + maxPts:
            return 1.0
        
        dp = [0.0] * (n + 1)
        
        # Base cases: scores from k to n are winning stopping states
        for i in range(k, n + 1):
            dp[i] = 1.0
            
        # Initial sliding window sum covering indices [k, k + maxPts - 1]
        window_sum = float(min(n - k + 1, maxPts))
        
        # Compute probabilities backward from k - 1 down to 0
        for i in range(k - 1, -1, -1):
            dp[i] = window_sum / maxPts
            
            # Slide the window one step to the left
            window_sum += dp[i]
            if i + maxPts <= n:
                window_sum -= dp[i + maxPts]
                
        return dp[0]