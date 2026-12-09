class Solution {
public:
    bool matchReplacement(string s, string sub, vector<vector<char>>& mappings) {
        int n = s.size(), m = sub.size();
        if (m > n) return false;
        if (s.find(sub) != string::npos) return true;
        static bitset<5000> pos[128];
        bool used[128] = {};
        for (int i = 0; i < n; ++i) {
            unsigned char c = s[i];
            if (!used[c]) { used[c] = true; pos[c].reset(); }
            pos[c].set(i);
        }
        bitset<5000> q[128];
        bool built[128] = {};
        vector<string> can(128);
        for (auto& p : mappings) can[(unsigned char)p[0]] += p[1];
        bitset<5000> r;
        for (int i = 0; i <= n - m; ++i) r.set(i);
        for (int j = 0; j < m; ++j) {
            unsigned char c = sub[j];
            if (!built[c]) {
                built[c] = true;
                if (used[c]) q[c] = pos[c];
                for (unsigned char x : can[c]) if (used[x]) q[c] |= pos[x];
            }
            r &= q[c] >> j;
            if (r.none()) return false;
        }
        return true;
    }
};