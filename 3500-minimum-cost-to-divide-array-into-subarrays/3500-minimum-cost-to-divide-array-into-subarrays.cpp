class Solution {
public:
    long long minimumCost(vector<int>& nums, vector<int>& cost, int k) {
        int n = nums.size(), p = 0, top = 0;
        long long total = 0, x = 0, c = 0, best = 0;
        for (int w : cost) total += w;
        total *= k;
        // C: prefix cost, B: dp - k * C, S: first x where the line is best
        static long long C[1001], B[1001], S[1001];
        C[0] = 0; B[0] = 0; S[0] = -1;
        auto start = [&](long long b) {
            long long a = b - B[top], d = c - C[top];
            return a > 0 ? (a + d - 1) / d : a / d;
        };
        for (int i = 0; i < n; ++i) {
            x += nums[i];
            while (p < top && S[p + 1] <= x) ++p;
            c += cost[i];
            best = x * (c - C[p]) + B[p] + total;
            long long b = best - k * c, t = start(b);
            while (t <= S[top]) { --top; t = start(b); }
            ++top;
            C[top] = c; B[top] = b; S[top] = t;
            p = min(p, top);
        }
        return best;
    }
};
