class Solution:
    def escapeGhosts(self, ghosts: list[list[int]], target: list[int]) -> bool:
        tx, ty = target
        
        # Minimum turns needed for you to reach the target from (0, 0) using Manhattan distance
        my_dist = abs(tx) + abs(ty)
        
        for gx, gy in ghosts:
            # Minimum turns needed for the current ghost to reach the target
            ghost_dist = abs(gx - tx) + abs(gy - ty)
            
            # If a ghost can reach the target before or at the exact same turn as you, it can either camp on the target or intercept you along your path
            if ghost_dist <= my_dist:
                return False
                
        # You are strictly closer to the target than every ghost, guaranteeing escape
        return True