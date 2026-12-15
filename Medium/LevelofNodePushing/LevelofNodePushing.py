class Solution:
    def nodeLevel(self, adj: list[list[int]], x: int) -> int:
        n = len(adj)
        if x < 0 or x >= n:
            return -1
        if x == 0:
            return 0

        dist = [-1] * n
        dist[0] = 0
        q: deque[int] = deque([0])

        while q:
            u = q.popleft()
            next_level = dist[u] + 1

            for v in adj[u]:
                if dist[v] == -1:
                    if v == x:
                        return next_level
                    dist[v] = next_level
                    q.append(v)

        return -1