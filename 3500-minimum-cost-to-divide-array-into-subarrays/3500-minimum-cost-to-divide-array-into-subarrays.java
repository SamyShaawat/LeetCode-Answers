class Solution {
    public long minimumCost(int[] nums, int[] cost, int k) {
        int n = nums.length, p = 0, top = 0;
        long total = 0, x = 0, c = 0, best = 0;
        for (int w : cost) total += w;
        total *= k;
        // C: prefix cost, B: dp - k * C, S: first x where the line is best
        long[] C = new long[n + 1], B = new long[n + 1], S = new long[n + 1];
        S[0] = -1;
        for (int i = 0; i < n; i++) {
            x += nums[i];
            while (p < top && S[p + 1] <= x) p++;
            c += cost[i];
            best = x * (c - C[p]) + B[p] + total;
            long b = best - k * c;
            long t = -Math.floorDiv(B[top] - b, c - C[top]);
            while (t <= S[top]) {
                top--;
                t = -Math.floorDiv(B[top] - b, c - C[top]);
            }
            top++;
            C[top] = c; B[top] = b; S[top] = t;
            p = Math.min(p, top);
        }
        return best;
    }
}
