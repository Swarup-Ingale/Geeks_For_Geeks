class Solution:
    def findAncestors(self, adj: list[list[int]]) -> list[list[int]]:
        V = len(adj)
        rev_adj: list[list[int]] = [[] for _ in range(V)]
        for u in range(V):
            for v in adj[u]:
                rev_adj[v].append(u)

        memo: list[set[int] | None] = [None] * V

        def dfs(node: int) -> set[int]:
            if memo[node] is not None:
                return memo[node]

            ancestors: set[int] = set()
            for parent in rev_adj[node]:
                ancestors.add(parent)
                ancestors.update(dfs(parent))

            memo[node] = ancestors
            return ancestors

        result: list[list[int]] = []
        for v in range(V):
            result.append(sorted(dfs(v)))
        return result