/**
 * @param {number[]} nums
 * @return {number}
 */
var minimumAverageDifference = function(nums) {
    const n = nums.length;
    let total = 0;
    for (const x of nums) total += x;
    let left = 0, best = Infinity, ans = 0;
    for (let i = 0; i < n; ++i) {
        left += nums[i];
        const r = n - i - 1;
        const d = Math.abs(Math.floor(left / (i + 1)) - (r ? Math.floor((total - left) / r) : 0));
        if (d < best) {
            best = d;
            ans = i;
            if (d === 0) break;
        }
    }
    return ans;
};