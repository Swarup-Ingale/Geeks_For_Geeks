class Solution:
    def pointCounts(self, n: int, intervals: list[list[int]]) -> list[int]:
        d = [0] * n

        for l, r, c in intervals:
            d[l] += c
            if r + 1 < n:
                d[r + 1] -= c

        for i in range(1, n):
            d[i] += d[i - 1]

        return d