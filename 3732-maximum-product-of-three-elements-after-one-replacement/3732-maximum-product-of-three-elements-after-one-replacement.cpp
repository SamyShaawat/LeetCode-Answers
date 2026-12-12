class Solution {
public:
    long long maxProduct(vector<int>& nums) {
        int a = 0, b = 0;
        for (int x : nums) {
            x = std::abs(x);
            if (x > a) {
                b = a;
                a = x;
            } else if (x > b) {
                b = x;
            }
        }
        return 100000LL * a * b;
    }
};
