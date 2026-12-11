class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False
        rf = t.rfind
        suf = []
        ap = suf.append
        j = m
        for c in reversed(s):
            j = rf(c, 0, j)
            if j < 0:
                break
            ap(j)
        else:
            return True
        suf.reverse()
        suf = [-1] * (n - 1 - len(suf)) + suf + [m]
        fd = t.find
        p = 0
        for c, q in zip(s, suf):
            if p < q:
                return True
            p = fd(c, p) + 1
            if not p:
                return False
        return True
