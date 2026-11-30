import sys

class Solution:
    def countPaths(self, adj: list[list[int]], u: int, v: int) -> int:
        if u == v:
            return 1

        sys.setrecursionlimit(max(sys.getrecursionlimit(), len(adj) * 2 + 100))
        mod = 10**9 + 7
        memo = [-1] * len(adj)

        def dfs(curr: int) -> int:
            if curr == v:
                return 1
            if memo[curr] != -1:
                return memo[curr]

            total = 0
            for nxt in adj[curr]:
                total = (total + dfs(nxt)) % mod

            memo[curr] = total
            return total

        return dfs(u)