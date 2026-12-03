class Solution:
    def graphColoring(self, adj, m):
        n = len(adj)
        color = [0] * n

        def is_safe(v: int, c: int) -> bool:
            for nxt in adj[v]:
                if color[nxt] == c:
                    return False
            return True

        def backtrack(v: int) -> bool:
            if v == n:
                return True

            for c in range(1, m + 1):
                if is_safe(v, c):
                    color[v] = c
                    if backtrack(v + 1):
                        return True
                    color[v] = 0

            return False

        return backtrack(0)