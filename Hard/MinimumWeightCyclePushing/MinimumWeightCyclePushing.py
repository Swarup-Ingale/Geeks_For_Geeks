import heapq

class Solution:
    def findMinCycle(self, adj: list[list[list[int]]]) -> int:
        n = len(adj)
        inf = float("inf")
        ans = inf

        def shortest_path_excluding(src: int, dst: int, skip_u: int, skip_v: int) -> float:
            dist = [inf] * n
            dist[src] = 0.0
            pq: list[tuple[float, int]] = [(0.0, src)]

            while pq:
                d, u = heapq.heappop(pq)
                if d > dist[u]:
                    continue
                if u == dst:
                    return d

                for v, w in adj[u]:
                    if (u == skip_u and v == skip_v) or (u == skip_v and v == skip_u):
                        continue
                    nd = d + w
                    if nd < dist[v]:
                        dist[v] = nd
                        heapq.heappush(pq, (nd, v))

            return inf

        for u in range(n):
            for v, w in adj[u]:
                if u < v:
                    sp = shortest_path_excluding(u, v, u, v)
                    if sp != inf:
                        ans = min(ans, sp + w)

        return -1 if ans == inf else int(ans)