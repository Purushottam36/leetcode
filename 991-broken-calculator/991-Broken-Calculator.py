class Solution:

  def brokenCalc(self, startValue: int, target: int) -> int:
    operations = 0

    # Work backward from target until it is less than or equal to startValue
    while target > startValue:
      if target % 2 == 0:
        # If target is even, halving it is always the optimal greedy step
        target //= 2
      else:
        # If target is odd, we must add 1 to make it divisible by 2
        target += 1
      operations += 1

    # Once target <= startValue, we can only increment by 1 to reach startValue
    return operations + (startValue - target)