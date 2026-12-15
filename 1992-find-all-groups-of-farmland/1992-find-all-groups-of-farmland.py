class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])
        result = []

        for r in range(m):
            for c in range(n):

                if land[r][c] == 0:
                    continue

                # Check if this is the top-left corner
                if r > 0 and land[r-1][c] == 1:
                    continue

                if c > 0 and land[r][c-1] == 1:
                    continue

                bottom = r
                right = c

                # Find bottom boundary
                while bottom + 1 < m and land[bottom+1][c] == 1:
                    bottom += 1

                # Find right boundary
                while right + 1 < n and land[r][right+1] == 1:
                    right += 1

                result.append([r, c, bottom, right])

        return result