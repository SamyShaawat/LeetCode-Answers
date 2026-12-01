class Solution {
    private static long gcd(long x, long y) {
        while (y != 0) {
            long t = x % y;
            x = y;
            y = t;
        }
        return x;
    }

    private static long lcm(long x, long y) {
        return x / gcd(x, y) * y;
    }

    public int nthUglyNumber(int n, int a, int b, int c) {
        long ab = lcm(a, b), bc = lcm(b, c), ac = lcm(a, c), abc = lcm(ab, c);
        long lo = 1;
        long hi = Math.min(2000000000L, (long) n * Math.min(a, Math.min(b, c)));
        while (lo < hi) {
            long m = (lo + hi) / 2;
            if (m / a + m / b + m / c - m / ab - m / bc - m / ac + m / abc < n) {
                lo = m + 1;
            } else {
                hi = m;
            }
        }
        return (int) lo;
    }
}
