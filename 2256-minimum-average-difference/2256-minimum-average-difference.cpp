class Solution {
public:
    int minimumAverageDifference(vector<int>& nums) {
        int n = nums.size();
        long long total = 0;
        for (int x : nums) total += x;
        long long left = 0, best = LLONG_MAX;
        int ans = 0;
        for (int i = 0; i < n; ++i) {
            left += nums[i];
            int r = n - i - 1;
            long long d = std::llabs(left / (i + 1) - (r ? (total - left) / r : 0));
            if (d < best) {
                best = d;
                ans = i;
                if (d == 0) break;
            }
        }
        return ans;
    }
};