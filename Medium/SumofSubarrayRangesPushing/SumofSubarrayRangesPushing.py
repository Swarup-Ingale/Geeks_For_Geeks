class Solution:
    def subarrayRanges(self, arr: list[int]) -> int:
        n = len(arr)
        t = 0

        s: list[int] = []
        for i in range(n + 1):
            while s and (i == n or arr[s[-1]] >= arr[i]):
                m = s.pop()
                l = s[-1] if s else -1
                t -= arr[m] * (m - l) * (i - m)
            s.append(i)

        s.clear()
        for i in range(n + 1):
            while s and (i == n or arr[s[-1]] <= arr[i]):
                m = s.pop()
                l = s[-1] if s else -1
                t += arr[m] * (m - l) * (i - m)
            s.append(i)

        return t