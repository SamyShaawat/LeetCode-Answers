/**
 * @param {number[]} nums
 * @return {number}
 */
var maxProduct = function(nums) {
    let a = 0, b = 0;
    for (let i = 0, n = nums.length; i < n; i++) {
        let x = nums[i];
        if (x < 0) x = -x;
        if (x > a) {
            b = a;
            a = x;
        } else if (x > b) {
            b = x;
        }
    }
    return a * b * 100000;
};
