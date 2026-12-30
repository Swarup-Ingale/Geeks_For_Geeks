class Solution:
    def minTime(self, times: list[int]) -> int:
        n = len(times)
        times.sort()

        if n == 1:
            return times[0]
        if n == 2:
            return times[1]

        t0, t1 = times[0], times[1]
        prev2 = t1          # dp[1]: 2 people
        prev1 = t0 + t1 + times[2]  # dp[2]: 3 people

        for i in range(3, n):
            ti = times[i]
            cur = min(
                prev1 + t0 + ti,
                prev2 + t0 + 2 * t1 + ti,
            )
            prev2, prev1 = prev1, cur

        return prev1