class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        g = {}
        deg = {}
        for a, b in pairs:
            if a in g: g[a].append(b)
            else: g[a] = [b]
            deg[a] = deg.get(a, 0) + 1
            deg[b] = deg.get(b, 0) - 1
        start = pairs[0][0]
        for k, v in deg.items():
            if v == 1:
                start = k
                break
        stack = [start]
        path = []
        push = stack.append
        pop = stack.pop
        add = path.append
        while stack:
            e = g.get(stack[-1])
            if e: push(e.pop())
            else: add(pop())
        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]
