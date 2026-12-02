class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        if not pairs:
            return s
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
        groups = [None] * n
        for i in range(n):
            r = i
            while p[r] != r:
                r = p[r]
            g = groups[r]
            if g is None:
                groups[r] = [i]
            else:
                g.append(i)
        res = list(s)
        for idx in groups:
            if idx and len(idx) > 1:
                for i, c in zip(idx, sorted([s[i] for i in idx])):
                    res[i] = c
        return ''.join(res)
