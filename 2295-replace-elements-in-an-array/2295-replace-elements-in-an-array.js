/**
 * @param {number[]} nums
 * @param {number[][]} operations
 * @return {number[]}
 */
var arrayChange = function(nums, operations) {
    const pos = new Int32Array(1000001);
    const n = nums.length;
    for (let i = 0; i < n; ++i) pos[nums[i]] = i;
    for (const [a, b] of operations) {
        const i = pos[a];
        nums[i] = b;
        pos[b] = i;
    }
    return nums;
};
