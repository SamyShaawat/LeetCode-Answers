class Solution {
    public int minLights(int[] lights) {
        int n = lights.length, top = 0, reach = 0;
        int[] starts = new int[n + 1], ends = new int[n + 1];
        for (int i = 0; i < n; ++i) {
            int v = lights[i];
            if (v == 0) continue;
            int l = i - v;
            if (l > reach) {
                starts[top] = reach;
                ends[top++] = l;
            } else {
                while (top > 0 && starts[top - 1] >= l) --top;
                if (top > 0) ends[top - 1] = Math.min(ends[top - 1], l);
            }
            reach = Math.max(reach, i + v + 1);
        }
        int ans = reach < n ? (n - reach + 2) / 3 : 0;
        for (int g = 0; g < top; ++g) ans += (ends[g] - starts[g] + 2) / 3;
        return ans;
    }
}
