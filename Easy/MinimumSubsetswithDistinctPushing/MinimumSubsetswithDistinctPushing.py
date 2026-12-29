class Solution:
    def minSubsets(self, arr: list[int]) -> int:
        freq: dict[int, int] = {}
        best = 0

        for x in arr:
            cnt = freq.get(x, 0) + 1
            freq[x] = cnt
            if cnt > best:
                best = cnt

        return best