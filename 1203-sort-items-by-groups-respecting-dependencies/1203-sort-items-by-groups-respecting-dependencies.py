from collections import deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        group_graph = [set() for _ in range(m)]
        group_indeg = [0] * m

        item_graph = [[] for _ in range(n)]
        item_indeg = [0] * n

        groups = [[] for _ in range(m)]
        for i in range(n):
            groups[group[i]].append(i)

        for i in range(n):
            for prev in beforeItems[i]:
                if group[prev] == group[i]:
                    item_graph[prev].append(i)
                    item_indeg[i] += 1
                else:
                    if group[i] not in group_graph[group[prev]]:
                        group_graph[group[prev]].add(group[i])
                        group_indeg[group[i]] += 1

        def topo(graph, indeg, nodes):
            q = deque([node for node in nodes if indeg[node] == 0])
            res = []
            while q:
                node = q.popleft()
                res.append(node)
                for neigh in graph[node]:
                    indeg[neigh] -= 1
                    if indeg[neigh] == 0:
                        q.append(neigh)
            return res if len(res) == len(nodes) else None

        group_order = topo(group_graph, group_indeg, range(m))
        if group_order is None:
            return []

        ans = []
        for g in group_order:
            item_order = topo(item_graph, item_indeg, groups[g])
            if item_order is None:
                return []
            ans.extend(item_order)

        return ans