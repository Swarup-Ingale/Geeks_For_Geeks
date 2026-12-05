class Solution:
    def countSCC(self, adj):
        n = len(adj)
        visited = [False] * n
        finish_stack: list[int] = []

        for start in range(n):
            if visited[start]:
                continue
            visited[start] = True
            dfs_stack: list[tuple[int, int]] = [(start, 0)]

            while dfs_stack:
                curr, idx = dfs_stack[-1]
                if idx < len(adj[curr]):
                    dfs_stack[-1] = (curr, idx + 1)
                    nxt = adj[curr][idx]
                    if not visited[nxt]:
                        visited[nxt] = True
                        dfs_stack.append((nxt, 0))
                else:
                    dfs_stack.pop()
                    finish_stack.append(curr)

        rev_adj: list[list[int]] = [[] for _ in range(n)]
        for u in range(n):
            for v in adj[u]:
                rev_adj[v].append(u)

        visited = [False] * n
        scc_count = 0

        while finish_stack:
            node = finish_stack.pop()
            if visited[node]:
                continue

            scc_count += 1
            visited[node] = True
            comp_stack = [node]

            while comp_stack:
                curr = comp_stack.pop()
                for nxt in rev_adj[curr]:
                    if not visited[nxt]:
                        visited[nxt] = True
                        comp_stack.append(nxt)

        return scc_count