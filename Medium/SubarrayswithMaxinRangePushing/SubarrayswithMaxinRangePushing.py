class Solution:
    def countSubarrays(self, arr: list[int], l: int, r: int) -> int:
        def count_le(bound: int) -> int:
            total = 0
            run = 0
            for x in arr:
                if x <= bound:
                    run += 1
                    total += run
                else:
                    run = 0
            return total

        return count_le(r) - count_le(l - 1)