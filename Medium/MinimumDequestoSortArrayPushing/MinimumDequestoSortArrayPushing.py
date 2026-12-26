class Solution:
    def minDeques(self, arr: list[int]) -> int:
        n = len(arr)
        if n <= 1:
            return n

        # pos[j] = original index in arr of the j-th smallest value
        pos = [idx for _, idx in sorted((val, idx) for idx, val in enumerate(arr))]

        deques = 1
        increasing = False  # False = decreasing phase, True = increasing phase

        for i in range(1, n):
            if not increasing:
                if pos[i] > pos[i - 1]:
                    increasing = True
            else:
                if pos[i] < pos[i - 1]:
                    deques += 1
                    increasing = False

        return deques