from collections import deque


class Solution:
    def diameter(self, adj: list) -> int:
        n = len(adj)

        def farthest_node(start: int) -> tuple[int, int]:
            dist = [-1] * n
            dist[start] = 0
            q: deque[int] = deque([start])

            best_node = start
            max_dist = 0

            while q:
                u = q.popleft()
                if dist[u] > max_dist:
                    max_dist = dist[u]
                    best_node = u

                for v in adj[u]:
                    if dist[v] == -1:
                        dist[v] = dist[u] + 1
                        q.append(v)

            return best_node, max_dist

        endpoint_u, _ = farthest_node(0)
        _, diameter_len = farthest_node(endpoint_u)
        return diameter_len