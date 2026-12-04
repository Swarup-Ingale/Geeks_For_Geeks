class Solution:
    def isCyclic(self, adj: list[list[int]]) -> bool:
        n = len(adj)
        state = [0] * n

        for start in range(n):
            if state[start] != 0:
                continue

            stack: list[tuple[int, object]] = [(start, iter(adj[start]))]
            state[start] = 1

            while stack:
                curr, it = stack[-1]
                try:
                    nxt = next(it)
                    if state[nxt] == 1:
                        return True
                    if state[nxt] == 0:
                        state[nxt] = 1
                        stack.append((nxt, iter(adj[nxt])))
                except StopIteration:
                    state[curr] = 2
                    stack.pop()

        return False