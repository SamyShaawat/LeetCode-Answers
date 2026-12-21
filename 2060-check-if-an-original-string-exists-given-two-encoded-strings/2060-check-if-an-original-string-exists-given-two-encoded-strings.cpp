class Solution {
public:
    bool possiblyEquals(string s1, string s2) {
        int n1 = s1.size(), n2 = s2.size();
        vector<vector<pair<int, int>>> r1(n1 + 1), r2(n2 + 1);
        auto parse = [](const string& s, vector<vector<pair<int, int>>>& r) {
            int n = s.size();
            for (int i = 0; i < n; ++i)
                if (isdigit(s[i]))
                    for (int k = i, v = 0; k < n && isdigit(s[k]);) {
                        v = v * 10 + (s[k] - '0');
                        r[i].push_back({++k, v});
                    }
        };
        parse(s1, r1);
        parse(s2, r2);
        constexpr int OFF = 10240, W = 20480;
        // quick DFS with a small budget: finds most "true" answers early
        unordered_set<int> seen;
        vector<array<int, 3>> st{{0, 0, 0}};
        for (int budget = 300; !st.empty() && budget;) {
            auto [i, j, d] = st.back();
            st.pop_back();
            if (!seen.insert((i * 41 + j) * (W + 1) + d + OFF).second) continue;
            --budget;
            if (!r1[i].empty()) {
                for (auto [k, v] : r1[i]) st.push_back({k, j, d + v});
            } else if (!r2[j].empty()) {
                for (auto [k, v] : r2[j]) st.push_back({i, k, d - v});
            } else if (d > 0) {
                if (j < n2) st.push_back({i, j + 1, d - 1});
            } else if (d < 0) {
                if (i < n1) st.push_back({i + 1, j, d + 1});
            } else if (i < n1) {
                if (j < n2 && s1[i] == s2[j]) st.push_back({i + 1, j + 1, 0});
            } else if (j == n2) return true;
        }
        if (st.empty()) return false;
        // bitset DP: bit (d + OFF) of dp[i][j] means difference d is reachable
        bitset<W> NEG, POS;
        for (int b = 0; b < OFF; ++b) NEG[b] = 1;
        POS = ~NEG;
        POS[OFF] = 0;
        vector<vector<bitset<W>>> dp(n1 + 1, vector<bitset<W>>(n2 + 1));
        dp[0][0][OFF] = 1;
        for (int i = 0; i <= n1; ++i) {
            for (int j = 0; j <= n2; ++j) {
                auto& S = dp[i][j];
                if (S.none()) continue;
                if (!r1[i].empty()) {
                    for (auto [k, v] : r1[i]) dp[k][j] |= S << v;
                    continue;
                }
                if (!r2[j].empty()) {
                    for (auto [k, v] : r2[j]) dp[i][k] |= S >> v;
                    continue;
                }
                if (j < n2) {
                    dp[i][j + 1] |= (S & POS) >> 1;
                    if (i < n1 && s1[i] == s2[j] && S[OFF]) dp[i + 1][j + 1][OFF] = 1;
                } else if (i == n1) return S[OFF];
                if (i < n1) dp[i + 1][j] |= (S & NEG) << 1;
            }
        }
        return false;
    }
};
