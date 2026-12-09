class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        if sub in s:
            return True
        if len(sub) > len(s):
            return False
        can = {}
        for a, b in mappings:
            can[a] = can.get(a, a) + b
        zero = dict.fromkeys(map(ord, set(s)), '0')
        cache = {}
        r = (1 << len(s)) - 1
        j = 0
        for c in sub:
            q = cache.get(c)
            if q is None:
                t = zero.copy()
                for x in can.get(c, c):
                    t[ord(x)] = '1'
                q = cache[c] = int(s.translate(t), 2)
            r &= q << j
            if not r:
                return False
            j += 1
        return True
