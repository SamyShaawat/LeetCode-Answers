class Solution {
public:
    vector<vector<int>> validArrangement(vector<vector<int>>& pairs) {
        unordered_map<int, vector<int>> g;
        unordered_map<int, int> deg;
        g.reserve(pairs.size() * 2);
        deg.reserve(pairs.size() * 2);
        for (auto& p : pairs) {
            g[p[0]].push_back(p[1]);
            ++deg[p[0]];
            --deg[p[1]];
        }
        int start = pairs[0][0];
        for (auto& [k, v] : deg) if (v == 1) { start = k; break; }
        vector<int> stk{start}, path;
        path.reserve(pairs.size() + 1);
        while (!stk.empty()) {
            auto& e = g[stk.back()];
            if (!e.empty()) { stk.push_back(e.back()); e.pop_back(); }
            else { path.push_back(stk.back()); stk.pop_back(); }
        }
        reverse(path.begin(), path.end());
        vector<vector<int>> res;
        res.reserve(pairs.size());
        for (size_t i = 0; i + 1 < path.size(); ++i) res.push_back({path[i], path[i + 1]});
        return res;
    }
};
