from collections import deque


class Solution:
    def isEulerCircuit(self, adj: list[list[int]]) -> int:
        n = len(adj)

        start = -1
        for i in range(n):
            if adj[i]:
                start = i
                break

        if start == -1:
            return 2

        visited = [False] * n
        visited[start] = True
        q: deque[int] = deque([start])

        while q:
            u = q.popleft()
            for v in adj[u]:
                if not visited[v]:
                    visited[v] = True
                    q.append(v)

        for i in range(n):
            if adj[i] and not visited[i]:
                return 0

        odd = sum(1 for i in range(n) if len(adj[i]) % 2 == 1)

        if odd == 0:
            return 2
        if odd == 2:
            return 1
        return 0