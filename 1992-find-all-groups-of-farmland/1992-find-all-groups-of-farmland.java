class Solution {
    public int[][] findFarmland(int[][] land) {
        int m = land.length, n = land[0].length;
        List<int[]> res = new ArrayList<>();
        for (int r = 0; r < m; r++) {
            int[] row = land[r];
            int[] up = r > 0 ? land[r - 1] : null;
            for (int c = 0; c < n; c++) {
                if (row[c] == 0) continue;
                int c2 = c;
                while (c2 + 1 < n && row[c2 + 1] == 1) c2++;
                if (up == null || up[c] == 0) {
                    int r2 = r;
                    while (r2 + 1 < m && land[r2 + 1][c] == 1) r2++;
                    res.add(new int[]{r, c, r2, c2});
                }
                c = c2 + 1;
            }
        }
        return res.toArray(new int[0][]);
    }
}
