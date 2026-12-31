class Solution:
    def angleClock(self, hour: int, minutes: int) -> float:
        # Minute hand moves 6 degrees per minute (360 / 60)
        minute_angle = minutes * 6
        
        # Hour hand moves 30 degrees per hour (360 / 12) plus 0.5 degrees per minute (30 / 60). Use (hour % 12) so that 12 o'clock is treated as 0 degrees.
        hour_angle = (hour % 12) * 30 + minutes * 0.5
        
        # Calculate the absolute difference between the two hands
        diff = abs(hour_angle - minute_angle)
        
        # Return the smaller of the two possible angles around the clock
        return min(diff, 360 - diff)