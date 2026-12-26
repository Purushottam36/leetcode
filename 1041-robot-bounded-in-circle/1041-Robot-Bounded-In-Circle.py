class Solution:
    def isRobotBounded(self, instructions: str) -> bool:
        # Direction vectors in clockwise order: North, East, South, West
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        
        # Start at origin (0, 0) facing North (index 0)
        x, y = 0, 0
        dir_idx = 0
        
        # Simulate one complete pass of the instructions
        for step in instructions:
            if step == 'G':
                # Move 1 unit forward in the current direction
                dx, dy = directions[dir_idx]
                x += dx
                y += dy
            elif step == 'R':
                # Turn 90 degrees clockwise
                dir_idx = (dir_idx + 1) % 4
            elif step == 'L':
                # Turn 90 degrees anti-clockwise (equivalent to +3 clockwise)
                dir_idx = (dir_idx + 3) % 4
                
        # Bounded if back at the origin OR not facing North (dir_idx != 0)
        return (x == 0 and y == 0) or dir_idx != 0