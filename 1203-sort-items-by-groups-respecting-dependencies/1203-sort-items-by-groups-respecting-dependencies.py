
from collections import deque, defaultdict

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:

        # Step 1: Assign a unique group to every ungrouped item
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Step 2: Create graphs and indegree arrays
        itemGraph = [[] for _ in range(n)]
        groupGraph = [[] for _ in range(m)]

        itemIndegree = [0] * n
        groupIndegree = [0] * m

        # Step 3: Build both graphs
        for i in range(n):
            for j in beforeItems[i]:
                # Item dependency: j must come before i
                itemGraph[j].append(i)
                itemIndegree[i] += 1

                # Group dependency
                if group[j] != group[i]:
                    groupGraph[group[j]].append(group[i])
                    groupIndegree[group[i]] += 1

        # Step 4: Topological sort helper (Kahn's algorithm)
        def topologicalSort(graph, indegree, size):
            queue = deque()

            for i in range(size):
                if indegree[i] == 0:
                    queue.append(i)

            order = []

            while queue:
                node = queue.popleft()
                order.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            if len(order) != size:
                return []

            return order

        # Step 5: Sort groups
        groupOrder = topologicalSort(
            groupGraph, groupIndegree, m
        )

        if not groupOrder:
            return []

        # Step 6: Sort items
        itemOrder = topologicalSort(
            itemGraph, itemIndegree, n
        )

        if not itemOrder:
            return []

        # Step 7: Group items according to their group
        groupedItems = defaultdict(list)

        for item in itemOrder:
            groupedItems[group[item]].append(item)

        # Step 8: Construct final result
        result = []

        for g in groupOrder:
            result.extend(groupedItems[g])

        return result
