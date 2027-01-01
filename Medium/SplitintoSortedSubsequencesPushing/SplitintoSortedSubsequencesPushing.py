class Solution:
    def minDecreasingSub(self, arr):
        tails: list[int] = []

        for x in arr:
            idx = bisect_right(tails, x)
            if idx == len(tails):
                tails.append(x)
            else:
                tails[idx] = x

        return len(tails)