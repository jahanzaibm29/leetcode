
from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:

        parent = list(range(len(s)))
        rank = [0] * len(s)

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
                parent[rootX] = rootY
            elif rank[rootX] > rank[rootY]:
                parent[rootY] = rootX
            else:
                parent[rootY] = rootX
                rank[rootX] += 1

        # Connect indices
        for i, j in pairs:
            union(i, j)

        # Group indices by connected component
        groups = defaultdict(list)

        for i in range(len(s)):
            groups[find(i)].append(i)

        # Rearrange characters within each component
        result = list(s)

        for indices in groups.values():
            chars = sorted(s[i] for i in indices)

            for i, char in zip(sorted(indices), chars):
                result[i] = char

        return ''.join(result)
