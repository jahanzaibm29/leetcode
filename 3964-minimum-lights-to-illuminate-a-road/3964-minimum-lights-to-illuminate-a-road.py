class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # Mark the ranges illuminated by existing bulbs
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)

                diff[left] += 1
                diff[right + 1] -= 1

        ans = 0
        coverage = 0
        next_uncovered = 0

        # Find positions that still need illumination
        for i in range(n):
            coverage += diff[i]

            if coverage == 0 and i >= next_uncovered:
                ans += 1
                next_uncovered = i + 3

        return ans