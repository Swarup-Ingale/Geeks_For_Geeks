class Solution:
    def shortestPath(self, adj: list[list[list[int]]], src: int, dest: int) -> list[int]:
        n = len(adj)
        INF = 10**18

        dist = [INF] * (n + 1)
        dist[dest] = 0
        pq: list[tuple[int, int]] = [(0, dest)]

        while pq:
            d, u = heapq.heappop(pq)
            if d > dist[u]:
                continue
            for v, w in adj[u - 1]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heapq.heappush(pq, (nd, v))

        if dist[src] == INF:
            return [-1]

        path = [src]
        curr = src
        while curr != dest:
            next_node = n + 1
            for v, w in adj[curr - 1]:
                if w + dist[v] == dist[curr] and v < next_node:
                    next_node = v
            curr = next_node
            path.append(curr)

        return path