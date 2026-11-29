from collections import deque

class Solution:
    def minEdges(self, adj: list[list[int]], u: int, v: int) -> int:
        if u == v:
            return 0
    
        n = len(adj)
        dist = [-1] * n
        dist[u] = 0
        q = deque([u])
    
        while q:
            curr = q.popleft()
            for nxt in adj[curr]:
                if dist[nxt] == -1:
                    dist[nxt] = dist[curr] + 1
                    if nxt == v:
                        return dist[nxt]
                    q.append(nxt)
    
        return -1