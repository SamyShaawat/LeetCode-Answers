/**
 * @param {number[][]} land
 * @return {number[][]}
 */
var findFarmland = function (land) {
    const m = land.length, n = land[0].length;
    const res = [];
    for (let r = 0; r < m; r++) {
        const row = land[r];
        const up = r > 0 ? land[r - 1] : null;
        for (let c = 0; c < n; c++) {
            if (row[c] === 0) continue;
            let c2 = c;
            while (c2 + 1 < n && row[c2 + 1] === 1) c2++;
            if (up === null || up[c] === 0) {
                let r2 = r;
                while (r2 + 1 < m && land[r2 + 1][c] === 1) r2++;
                res.push([r, c, r2, c2]);
            }
            c = c2 + 1;
        }
    }
    return res;
};
