from collections import deque

class Solution:
	def isCycle(self, adj: list) -> bool:
	    n = len(adj)
        visited = [False] * n

        for start in range(n):
            if visited[start]:
                continue

            visited[start] = True
            q: deque[tuple[int, int]] = deque([(start, -1)])

            while q:
                curr, parent = q.popleft()
                for nxt in adj[curr]:
                    if not visited[nxt]:
                        visited[nxt] = True
                        q.append((nxt, curr))
                    elif nxt != parent:
                        return True

        return False