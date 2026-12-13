class Solution:
    def longestCycle(self, adj: list[list[int]]) -> int:
        n = len(adj)
        nxt = [edges[0] if edges else -1 for edges in adj]

        visited = [False] * n
        step = [-1] * n
        best = -1

        for start in range(n):
            if visited[start]:
                continue

            path: list[int] = []
            curr = start
            d = 0

            while curr != -1 and not visited[curr]:
                if step[curr] != -1:
                    best = max(best, d - step[curr])
                    break

                step[curr] = d
                path.append(curr)
                d += 1
                curr = nxt[curr]

            for node in path:
                step[node] = -1
                visited[node] = True

        return best