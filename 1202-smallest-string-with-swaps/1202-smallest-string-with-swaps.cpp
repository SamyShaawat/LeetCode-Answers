class Solution {
public:
    string smallestStringWithSwaps(string s, vector<vector<int>>& pairs) {
        int n = s.size();
        vector<int> p(n);
        iota(p.begin(), p.end(), 0);
        auto find = [&](int x) {
            while (p[x] != x) x = p[x] = p[p[x]];
            return x;
        };
        for (auto& e : pairs) {
            int a = find(e[0]), b = find(e[1]);
            if (a != b) p[a] = b;
        }
        vector<vector<int>> groups(n);
        for (int i = 0; i < n; ++i) groups[find(i)].push_back(i);
        for (auto& idx : groups) {
            if (idx.size() < 2) continue;
            string cs;
            cs.reserve(idx.size());
            for (int i : idx) cs += s[i];
            sort(cs.begin(), cs.end());
            for (size_t k = 0; k < idx.size(); ++k) s[idx[k]] = cs[k];
        }
        return s;
    }
};
