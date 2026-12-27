class Solution:
    def bitonicArray(self, n: int, l: int, r: int) -> list[int]:
        if n > 2 * (r - l) + 1:
            return [-1]

        p = max(1, n - (r - l + 1))
        res = list(range(r - p, r + 1))
        res.extend(range(r - 1, r - (n - p), -1))
        return res