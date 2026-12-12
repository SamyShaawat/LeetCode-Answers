class Solution {
    public long maxProduct(int[] nums) {
        int a = 0, b = 0;
        for (int x : nums) {
            if (x < 0) x = -x;
            if (x > a) {
                b = a;
                a = x;
            } else if (x > b) {
                b = x;
            }
        }
        return 100000L * a * b;
    }
}
