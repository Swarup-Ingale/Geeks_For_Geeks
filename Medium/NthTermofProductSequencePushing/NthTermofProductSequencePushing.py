class Solution:
    def findNthTerm(self, n: int, arr: list[int]) -> int:
        MOD = 1_000_000_007
        k = len(arr)
        f = [x % MOD for x in arr]

        if n < k:
            return f[n]

        prod = 1
        for x in f[:k]:
            prod = (prod * x) % MOD

        f.append(prod)
        for i in range(k + 1, n + 1):
            inv = pow(f[i - k - 1], MOD - 2, MOD)
            prod = (prod * f[i - 1]) % MOD
            prod = (prod * inv) % MOD
            f.append(prod)

        return f[n]