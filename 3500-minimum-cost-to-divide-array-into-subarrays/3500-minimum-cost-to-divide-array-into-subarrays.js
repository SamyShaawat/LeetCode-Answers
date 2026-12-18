/**
 * @param {number[]} nums
 * @param {number[]} cost
 * @param {number} k
 * @return {number}
 */
var minimumCost = function(nums, cost, k) {
    const n = nums.length;
    let total = 0, x = 0, c = 0, best = 0, p = 0, top = 0;
    for (let i = 0; i < n; i++) total += cost[i];
    total *= k;
    // C: prefix cost, B: dp - k * C, S: first x where the line is best
    const C = new Float64Array(n + 1), B = new Float64Array(n + 1), S = new Float64Array(n + 1);
    S[0] = -1;
    for (let i = 0; i < n; i++) {
        x += nums[i];
        while (p < top && S[p + 1] <= x) p++;
        c += cost[i];
        best = x * (c - C[p]) + B[p] + total;
        const b = best - k * c;
        let t = Math.ceil((b - B[top]) / (c - C[top]));
        while (t <= S[top]) {
            top--;
            t = Math.ceil((b - B[top]) / (c - C[top]));
        }
        top++;
        C[top] = c; B[top] = b; S[top] = t;
        p = Math.min(p, top);
    }
    return best;
};
