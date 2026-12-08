import heapq

class Solution:
    def primMST(self, adj: list[list[list[int]]]) -> int:
        n = len(adj)
        visited = [False] * n

        min_heap: list[tuple[int, int]] = [(0, 0)]
        mst_weight = 0
        edges_used = 0

        while min_heap and edges_used < n:
            w, u = heapq.heappop(min_heap)
            if visited[u]:
                continue

            visited[u] = True
            mst_weight += w
            edges_used += 1

            for v, edge_w in adj[u]:
                if not visited[v]:
                    heapq.heappush(min_heap, (edge_w, v))

        return mst_weight