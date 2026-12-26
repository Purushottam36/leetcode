from typing import List

class Solution:

    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        # Initialize a boolean array of size 101 to track bulbs 1 through 100.
        # Index 0 is unused. False = OFF, True = ON.
        is_on = [False] * 101

        # Iterate through each bulb number in the input list
        for b in bulbs:
            # Flip the state of the current bulb (True becomes False, False becomes True)
            is_on[b] = not is_on[b]

        # Collect all bulb numbers from 1 to 100 that remain ON (True).
        # Iterating in order from 1 to 100 naturally sorts the result in ascending order.
        return [i for i in range(1, 101) if is_on[i]]