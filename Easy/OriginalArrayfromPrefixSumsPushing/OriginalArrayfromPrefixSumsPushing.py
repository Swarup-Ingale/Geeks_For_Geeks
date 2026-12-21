class Solution:
    def decodeArray(self, presum: list[int]) -> list[int]:
        n = len(presum)
        arr = [0] * n
        arr[0] = presum[0]

        for i in range(1, n):
            arr[i] = presum[i] - presum[i - 1]

        return arr