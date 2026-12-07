class Solution:
    def findCheapestCost(self, V: int, edges: list[list[int]], src: int, dst: int, k: int) -> int:
        if src == dst:
            return 0

        inf = float("inf")
        dist = [inf] * V
        dist[src] = 0

        for _ in range(k + 1):
            temp = dist[:]
            for u, v, w in edges:
                if dist[u] != inf and dist[u] + w < temp[v]:
                    temp[v] = dist[u] + w
            dist = temp

        return -1 if dist[dst] == inf else int(dist[dst])