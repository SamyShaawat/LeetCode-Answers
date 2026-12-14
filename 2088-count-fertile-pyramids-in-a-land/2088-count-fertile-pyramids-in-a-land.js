/**
 * @param {number[][]} grid
 * @return {number}
 */
var countPyramids = function(grid) {
    const m = grid.length, n = grid[0].length, w = n + 1;
    const len = (m * w + 31) >> 5, ws = n >> 5, bs = n & 31;

    const count = (flip) => {
        const g = new Int32Array(len + ws + 3);
        for (let r = 0; r < m; r++) {
            const row = grid[flip ? m - 1 - r : r];
            for (let c = 0, b = r * w; c < n; c++, b++) g[b >> 5] |= row[c] << (b & 31);
        }
        const p = g.slice();
        let ans = 0, any = 1;
        while (any) {
            any = 0;
            let a = p[ws], b = p[ws + 1];
            let q = a & (a >>> 1 | b << 31) & (a >>> 2 | b << 30);
            for (let i = 0; i < len; i++) {
                a = b;
                b = p[i + ws + 2];
                const next = a & (a >>> 1 | b << 31) & (a >>> 2 | b << 30);
                let v = (q >>> bs | next << 1 << (31 - bs)) & g[i];
                p[i] = v;
                q = next;
                if (v) {
                    any = 1;
                    v -= v >>> 1 & 0x55555555;
                    v = (v & 0x33333333) + (v >>> 2 & 0x33333333);
                    ans += Math.imul(v + (v >>> 4) & 0x0f0f0f0f, 0x01010101) >>> 24;
                }
            }
        }
        return ans;
    };

    return count(false) + count(true);
};
