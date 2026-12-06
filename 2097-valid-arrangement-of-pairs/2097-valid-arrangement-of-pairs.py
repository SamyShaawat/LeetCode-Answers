class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        g = defaultdict(list)
        for a, b in pairs:
            g[a].append(b)
        indeg = Counter(b for _, b in pairs)
        start = pairs[0][0]
        for a, e in g.items():
            if len(e) - indeg[a] == 1:
                start = a
                break
        stack = [start]
        path = []
        push = stack.append
        pop = stack.pop
        add = path.append
        while stack:
            e = g[stack[-1]]
            if e: push(e.pop())
            else: add(pop())
        path.reverse()
        return list(map(list, zip(path, path[1:])))
