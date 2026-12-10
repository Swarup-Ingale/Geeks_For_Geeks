from collections import deque

class Solution:
    def shortCycle(self, adj: list[list[int]]) -> int:
        V = len(adj)
        inf = 10**9
        best = inf

        for start in range(V):
            dist = [-1] * V
            parent = [-1] * V
            dist[start] = 0
            q: deque[int] = deque([start])

            while q:
                u = q.popleft()
                if 2 * dist[u] + 1 >= best:
                    break

                for v in adj[u]:
                    if v == parent[u]:
                        continue
                    if dist[v] == -1:
                        dist[v] = dist[u] + 1
                        parent[v] = u
                        q.append(v)
                    else:
                        cycle_len = dist[u] + dist[v] + 1
                        if cycle_len < best:
                            best = cycle_len
                            if best == 3:
                                return 3

        return -1 if best == inf else best