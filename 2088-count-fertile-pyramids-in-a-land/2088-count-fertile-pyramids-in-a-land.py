class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        def count(grid):
            dp = [row[:] for row in grid]
            ans = 0

            for r in range(m - 2, -1, -1):
                for c in range(1, n - 1):
                    if dp[r][c] == 1:
                        dp[r][c] = 1 + min(
                            dp[r + 1][c - 1],
                            dp[r + 1][c],
                            dp[r + 1][c + 1]
                        )

                        ans += dp[r][c] - 1

            return ans

        return count(grid) + count(grid[::-1])