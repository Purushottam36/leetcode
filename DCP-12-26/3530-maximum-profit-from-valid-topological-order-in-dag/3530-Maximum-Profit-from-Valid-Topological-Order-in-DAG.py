class Solution:
    def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:
        # prereq[v] stores a bitmask of all nodes u that must come before v (u -> v)
        prereq = [0] * n
        for u, v in edges:
            prereq[v] |= (1 << u)

        # Total number of subsets of n nodes is 2^n
        total_masks = 1 << n
        
        # dp[mask] = max profit after processing the subset of nodes in 'mask'
        dp = [-1] * total_masks # -1 denotes an unreachable state (invalid topological prefix)
        
        # Base case: 0 nodes processed gives 0 profit
        dp[0] = 0

        # Iterate through all subsets in increasing order of mask value
        for mask in range(total_masks):
            # Skip states that cannot be reached via a valid topological order
            if dp[mask] == -1:
                continue

            # 1-based position for the next node to be placed
            pos = mask.bit_count() + 1

            # Check every node v to see if it can be placed next
            for v in range(n):
                is_unvisited = not (mask & (1 << v))
                prereqs_met = (mask & prereq[v]) == prereq[v]

                # Valid transition if v is not yet visited and all its prerequisites are in 'mask'
                if is_unvisited and prereqs_met:
                    next_mask = mask | (1 << v)
                    profit = dp[mask] + score[v] * pos
                    
                    # Keep the best profit found for next_mask
                    if profit > dp[next_mask]:
                        dp[next_mask] = profit

        # The full mask (all n bits set) holds the optimal total profit
        return dp[total_masks - 1]