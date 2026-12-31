class Solution:
    def rotation(self, n: int) -> list[int]:
        bit = [0] * (n + 1)
        for i in range(1, n + 1):
            bit[i] = i & -i

        def add(idx: int, delta: int) -> None:
            while idx <= n:
                bit[idx] += delta
                idx += idx & -idx

        def find_kth(target: int) -> int:
            idx = 0
            step = 1 << (n.bit_length() - 1)
            while step:
                nxt = idx + step
                if nxt <= n and bit[nxt] < target:
                    target -= bit[nxt]
                    idx = nxt
                step >>= 1
            return idx + 1

        ans = [0] * n
        pos = 0
        for k in range(1, n + 1):
            rem = n - k + 1
            pos = (pos + k) % rem
            slot = find_kth(pos + 1)
            ans[slot - 1] = k
            add(slot, -1)

        return ans