class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False
        suf = [-1] * n
        suf[-1] = j = m
        rf = t.rfind
        for i in range(n - 1, 0, -1):
            j = rf(s[i], 0, j)
            if j < 0:
                break
            suf[i - 1] = j
        fd = t.find
        p = 0
        for c, q in zip(s, suf):
            if p < q:
                return True
            p = fd(c, p) + 1
            if not p:
                return False
        return True
