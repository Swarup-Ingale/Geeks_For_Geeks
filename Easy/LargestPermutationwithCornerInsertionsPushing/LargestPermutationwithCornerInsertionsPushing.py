class Solution:
    def largestPermutation(self, arr: list[int]) -> list[int]:
        f, b = [], []

        for x in arr:
            if not f or x >= f[-1]:
                f.append(x)
            else:
                b.append(x)

        f.reverse()
        f.extend(b)
        return f