class Solution {
public:
    vector<vector<int>> findFarmland(vector<vector<int>>& land) {
        const int m = land.size(), n = land[0].size();
        vector<vector<int>> res;
        for (int r = 0; r < m; ++r) {
            const int* row = land[r].data();
            const int* up = r ? land[r - 1].data() : nullptr;
            for (int c = 0; c < n; ++c) {
                if (!row[c]) continue;
                int c2 = c;
                while (c2 + 1 < n && row[c2 + 1]) ++c2;
                if (!up || !up[c]) {
                    int r2 = r;
                    while (r2 + 1 < m && land[r2 + 1][c]) ++r2;
                    res.push_back({r, c, r2, c2});
                }
                c = c2 + 1;
            }
        }
        return res;
    }
};
