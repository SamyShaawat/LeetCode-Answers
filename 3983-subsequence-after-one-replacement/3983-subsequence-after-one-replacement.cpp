class Solution {
public:
    bool canMakeSubsequence(string s, string t) {
        int n = s.size(), m = t.size();
        if (n > m) return false;
        vector<int> suf(n + 1, -1);
        suf[n] = m;
        for (int i = n - 1, j = m - 1; i >= 0; --i) {
            while (j >= 0 && t[j] != s[i]) --j;
            if (j < 0) break;
            suf[i] = j--;
        }
        for (int i = 0, p = 0; i < n; ++i) {
            if (p < suf[i + 1]) return true;
            while (p < m && t[p] != s[i]) ++p;
            if (p == m) return false;
            ++p;
        }
        return true;
    }
};
