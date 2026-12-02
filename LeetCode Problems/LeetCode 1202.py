
class Solution:
    def smallestStringWithSwaps(self, s, pairs):

        parent = list(range(len(s)))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            px = find(x)
            py = find(y)

            if px != py:
                parent[px] = py

        # Step 1: Connect indices
        for a, b in pairs:
            union(a, b)

        # Step 2: Group characters
        from collections import defaultdict

        groups = defaultdict(list)

        for i, ch in enumerate(s):
            groups[find(i)].append(ch)

        # Step 3: Sort each group
        for group in groups.values():
            group.sort(reverse=True)

        # Step 4: Build smallest string
        result = []

        for i in range(len(s)):
            root = find(i)
            result.append(groups[root].pop())

        return ''.join(result)
