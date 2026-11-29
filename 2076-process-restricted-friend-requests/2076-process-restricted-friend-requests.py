
class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:

        parent = list(range(n))
        rank = [1] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            rootX = find(x)
            rootY = find(y)

            if rootX == rootY:
                return

            if rank[rootX] < rank[rootY]:
                rootX, rootY = rootY, rootX

            parent[rootY] = rootX
            rank[rootX] += rank[rootY]

        ans = []

        for u, v in requests:
            rootU = find(u)
            rootV = find(v)

            if rootU == rootV:
                ans.append(True)
                continue

            canAccept = True

            for x, y in restrictions:
                rootX = find(x)
                rootY = find(y)

                if (rootX == rootU and rootY == rootV) or \
                   (rootX == rootV and rootY == rootU):
                    canAccept = False
                    break

            if canAccept:
                union(rootU, rootV)
                ans.append(True)
            else:
                ans.append(False)

        return ans
