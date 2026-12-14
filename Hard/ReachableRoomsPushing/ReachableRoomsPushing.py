class Solution:
    def reachableRooms(self, n: int, gates: list[list[int]]) -> int:
        adj: list[list[int]] = [[] for _ in range(n + 1)]
        radj: list[list[int]] = [[] for _ in range(n + 1)]

        for u, v in gates:
            adj[u].append(v)
            radj[v].append(u)

        visited = [False] * (n + 1)
        order: list[int] = []

        for start in range(1, n + 1):
            if visited[start]:
                continue
            stack: list[tuple[int, int]] = [(start, 0)]
            visited[start] = True

            while stack:
                u, idx = stack[-1]
                if idx < len(adj[u]):
                    stack[-1] = (u, idx + 1)
                    v = adj[u][idx]
                    if not visited[v]:
                        visited[v] = True
                        stack.append((v, 0))
                else:
                    stack.pop()
                    order.append(u)

        comp = [-1] * (n + 1)
        scc_sizes: list[int] = []

        for start in reversed(order):
            if comp[start] != -1:
                continue
            scc_id = len(scc_sizes)
            size = 0
            stack_rev = [start]
            comp[start] = scc_id

            while stack_rev:
                u = stack_rev.pop()
                size += 1
                for v in radj[u]:
                    if comp[v] == -1:
                        comp[v] = scc_id
                        stack_rev.append(v)

            scc_sizes.append(size)

        num_scc = len(scc_sizes)
        has_out = [False] * num_scc
        for u, v in gates:
            if comp[u] != comp[v]:
                has_out[comp[u]] = True

        sink_count = 0
        sink_size = 0
        for c in range(num_scc):
            if not has_out[c]:
                sink_count += 1
                sink_size = scc_sizes[c]

        return sink_size if sink_count == 1 else 0