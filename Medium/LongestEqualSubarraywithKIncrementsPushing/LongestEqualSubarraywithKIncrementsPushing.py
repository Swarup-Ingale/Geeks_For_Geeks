from collections import deque

class Solution:
    def longestEqualK(self, arr: list[int], k: int) -> int:
        n = len(arr)
        dq: deque[int] = deque()
        window_sum = 0
        left = 0
        best = 0

        for right in range(n):
            val = arr[right]
            window_sum += val

            while dq and arr[dq[-1]] <= val:
                dq.pop()
            dq.append(right)

            while (right - left + 1) * arr[dq[0]] - window_sum > k:
                window_sum -= arr[left]
                left += 1
                if dq[0] < left:
                    dq.popleft()

            best = max(best, right - left + 1)

        return best