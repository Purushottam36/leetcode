class Solution:
    def prisonAfterNDays(self, cells: list[int], n: int) -> list[int]:
        def next_day(state: list[int]) -> list[int]:
            return [
                1 if 0 < i < 7 and state[i - 1] == state[i + 1] else 0
                for i in range(8)
            ]

        seen = {}
        day = 0

        while day < n:
            state_tuple = tuple(cells)
            if state_tuple in seen:
                # Cycle detected: fast-forward remaining days
                cycle_length = day - seen[state_tuple]
                remaining_days = (n - day) % cycle_length
                for _ in range(remaining_days):
                    cells = next_day(cells)
                return cells

            seen[state_tuple] = day
            cells = next_day(cells)
            day += 1

        return cells