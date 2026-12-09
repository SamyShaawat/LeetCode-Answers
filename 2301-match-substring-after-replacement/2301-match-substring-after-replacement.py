class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        can = {}
        for a, b in mappings:
            can[a] = can.get(a, a) + b
        mask = {}
        get = mask.get
        bit = 1
        for c in sub:
            for x in can.get(c, c):
                mask[x] = get(x, 0) | bit
            bit <<= 1
        hi = bit >> 1
        d = 0
        for ch in s:
            d = ((d << 1) | 1) & get(ch, 0)
            if d & hi:
                return True
        return False
