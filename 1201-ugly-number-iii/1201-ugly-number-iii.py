from math import lcm

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(ab, c)
        lo = 1
        hi = min(2000000000, n * min(a, b, c))
        while lo < hi:
            m = (lo + hi) >> 1
            if m // a + m // b + m // c - m // ab - m // bc - m // ac + m // abc < n:
                lo = m + 1
            else:
                hi = m
        return lo
