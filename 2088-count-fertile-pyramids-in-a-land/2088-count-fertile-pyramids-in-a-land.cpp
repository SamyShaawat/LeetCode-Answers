class Solution {
    using Bits = bitset<101056>;

    int count(const Bits& g, int s) {
        int ans = 0;
        Bits p = g;
        while (p.any()) {
            p = (p & (p >> 1) & (p >> 2)) >> s & g;
            ans += p.count();
        }
        return ans;
    }

public:
    int countPyramids(vector<vector<int>>& grid) {
        int m = grid.size(), n = grid[0].size(), w = n + 1;
        Bits down, up;
        for (int r = 0; r < m; ++r)
            for (int c = 0; c < n; ++c)
                if (grid[r][c]) {
                    down.set(r * w + c);
                    up.set((m - 1 - r) * w + c);
                }
        return count(down, n) + count(up, n);
    }
};
