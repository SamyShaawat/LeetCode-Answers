class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n = len(s)
        p = list(range(n))
        for a, b in pairs:
            while p[a] != a:
                p[a] = p[p[a]]
                a = p[a]
            while p[b] != b:
                p[b] = p[p[b]]
                b = p[b]
            if a != b:
                p[a] = b
        groups = {}
        for i in range(n):
            r = i
            while p[r] != r:
                p[r] = p[p[r]]
                r = p[r]
            g = groups.get(r)
            if g is None:
                groups[r] = [i]
            else:
                g.append(i)
        res = list(s)
        for idx in groups.values():
            if len(idx) > 1:
                for i, c in zip(idx, sorted([res[i] for i in idx])):
                    res[i] = c
        return ''.join(res)
