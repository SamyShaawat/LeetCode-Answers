class Solution {
    public int countPyramids(int[][] grid) {
        return count(grid, false) + count(grid, true);
    }

    private int count(int[][] grid, boolean flip) {
        int m = grid.length, n = grid[0].length, w = n + 1;
        int len = (m * w + 63) >> 6, ws = n >> 6, bs = n & 63;
        long[] g = new long[len + ws + 3];
        for (int r = 0; r < m; r++) {
            int[] row = grid[flip ? m - 1 - r : r];
            for (int c = 0, b = r * w; c < n; c++, b++)
                g[b >> 6] |= (long) row[c] << b;
        }
        long[] p = g.clone();
        int ans = 0;
        long any = 1;
        while (any != 0) {
            any = 0;
            long a = p[ws], b = p[ws + 1];
            long q = a & (a >>> 1 | b << 63) & (a >>> 2 | b << 62);
            for (int i = 0; i < len; i++) {
                a = b;
                b = p[i + ws + 2];
                long next = a & (a >>> 1 | b << 63) & (a >>> 2 | b << 62);
                long v = (q >>> bs | next << 1 << (63 - bs)) & g[i];
                p[i] = v;
                any |= v;
                ans += Long.bitCount(v);
                q = next;
            }
        }
        return ans;
    }
}
