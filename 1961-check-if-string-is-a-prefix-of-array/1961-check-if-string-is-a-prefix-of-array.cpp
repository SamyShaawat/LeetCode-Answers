class Solution {
public:
    bool isPrefixString(string s, vector<string>& words) {
        size_t i = 0, n = s.size();
        for (const string& w : words) {
            if (s.compare(i, w.size(), w) != 0) return false;
            i += w.size();
            if (i == n) return true;
        }
        return false;
    }
};
