class Solution {
public:
    int firstMatchingIndex(string s) {
        int n = s.size() - 1;
        for (int i = 0, h = (n + 2) >> 1; i < h; ++i)
            if (s[i] == s[n - i]) return i;
        return -1;
    }
};
