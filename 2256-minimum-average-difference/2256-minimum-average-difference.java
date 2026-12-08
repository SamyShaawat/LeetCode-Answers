class Solution {
    public int minimumAverageDifference(int[] nums) {
        int n = nums.length;
        long total = 0;
        for (int x : nums) total += x;
        long left = 0, best = Long.MAX_VALUE;
        int ans = 0;
        for (int i = 0; i < n; ++i) {
            left += nums[i];
            int r = n - i - 1;
            long d = Math.abs(left / (i + 1) - (r != 0 ? (total - left) / r : 0));
            if (d < best) {
                best = d;
                ans = i;
                if (d == 0) break;
            }
        }
        return ans;
    }
}