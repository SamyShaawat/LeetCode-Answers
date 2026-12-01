class Solution {
public:
    int nthUglyNumber(int n, int a, int b, int c) {
        long long ab = std::lcm((long long)a, (long long)b);
        long long bc = std::lcm((long long)b, (long long)c);
        long long ac = std::lcm((long long)a, (long long)c);
        long long abc = std::lcm(ab, (long long)c);
        long long lo = 1;
        long long hi = std::min(2000000000LL, (long long)n * std::min({a, b, c}));
        while (lo < hi) {
            long long m = (lo + hi) / 2;
            if (m / a + m / b + m / c - m / ab - m / bc - m / ac + m / abc < n) {
                lo = m + 1;
            } else {
                hi = m;
            }
        }
        return (int)lo;
    }
};
