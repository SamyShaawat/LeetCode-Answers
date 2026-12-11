class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False
        suf = [-1] * (n + 1)
        suf[n] = j = m
        rf = t.rfind
        for i in range(n - 1, -1, -1):
            j = rf(s[i], 0, j)
            if j < 0:
                break
            suf[i] = j
        fd = t.find
        p = 0
        for i in range(n):
            if p < suf[i + 1]:
                return True
            p = fd(s[i], p) + 1
            if not p:
                return False
        return True
