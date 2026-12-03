class Solution(object):
    def sortItems(self, n, m, group, beforeItems):
        for i in range(n):
                    if group[i] == -1:
                        group[i] = m
                        m += 1
        
                # Graphs and indegrees
                groupGraph = defaultdict(list)
                itemGraph = defaultdict(list)
        
                groupIndegree = [0] * m
                itemIndegree = [0] * n
        
                # Build graphs
                for i in range(n):
                    for prev in beforeItems[i]:
        
                        if group[prev] == group[i]:
                            itemGraph[prev].append(i)
                            itemIndegree[i] += 1
        
                        else:
                            groupGraph[group[prev]].append(group[i])
                            groupIndegree[group[i]] += 1
        
                # Topological sort helper
                def topoSort(graph, indegree, size):
                    q = deque()
        
                    for i in range(size):
                        if indegree[i] == 0:
                            q.append(i)
        
                    result = []
        
                    while q:
                        node = q.popleft()
                        result.append(node)
        
                        for nei in graph[node]:
                            indegree[nei] -= 1
        
                            if indegree[nei] == 0:
                                q.append(nei)
        
                    return result if len(result) == size else []
        
                # Sort groups
                sortedGroups = topoSort(groupGraph, groupIndegree, m)
        
                if not sortedGroups:
                    return []
        
                # Sort items
                sortedItems = topoSort(itemGraph, itemIndegree, n)
        
                if not sortedItems:
                    return []
        
                # Group items according to their sorted order
                groupedItems = defaultdict(list)
        
                for item in sortedItems:
                    groupedItems[group[item]].append(item)
        
                # Construct final answer
                ans = []
        
                for g in sortedGroups:
                    ans.extend(groupedItems[g])
        
                return ans
