class Solution {
    public int minimumBuckets(String hamsters) {
        char[] s = hamsters.toCharArray();
        int n = s.length, ans = 0;
        for (int i = 0; i < n; ++i) {
            if (s[i] != 'H') continue;
            if (i > 0 && s[i - 1] == 'B') continue;
            if (i + 1 < n && s[i + 1] == '.') { s[i + 1] = 'B'; ++ans; ++i; }
            else if (i > 0 && s[i - 1] == '.') ++ans;
            else return -1;
        }
        return ans;
    }
}