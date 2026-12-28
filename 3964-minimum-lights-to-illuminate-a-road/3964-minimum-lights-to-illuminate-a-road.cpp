class Solution {
public:
    int minLights(vector<int>& lights) {
        int n = lights.size(), top = 0, reach = 0;
        vector<int> starts(n + 1), ends(n + 1);
        for (int i = 0; i < n; ++i) {
            int v = lights[i];
            if (!v) continue;
            int l = i - v;
            if (l > reach) {
                starts[top] = reach;
                ends[top++] = l;
            } else {
                while (top && starts[top - 1] >= l) --top;
                if (top) ends[top - 1] = std::min(ends[top - 1], l);
            }
            reach = std::max(reach, i + v + 1);
        }
        int ans = reach < n ? (n - reach + 2) / 3 : 0;
        for (int g = 0; g < top; ++g) ans += (ends[g] - starts[g] + 2) / 3;
        return ans;
    }
};
