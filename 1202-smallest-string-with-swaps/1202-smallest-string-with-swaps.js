/**
 * @param {string} s
 * @param {number[][]} pairs
 * @return {string}
 */
var smallestStringWithSwaps = function(s, pairs) {
    const n = s.length;
    const p = new Int32Array(n);
    for (let i = 0; i < n; i++) p[i] = i;
    const find = (x) => {
        while (p[x] !== x) x = p[x] = p[p[x]];
        return x;
    };
    for (const [x, y] of pairs) {
        const a = find(x), b = find(y);
        if (a !== b) p[a] = b;
    }
    const groups = new Map();
    for (let i = 0; i < n; i++) {
        const r = find(i);
        let g = groups.get(r);
        if (!g) groups.set(r, g = []);
        g.push(i);
    }
    const res = s.split('');
    for (const idx of groups.values()) {
        if (idx.length < 2) continue;
        const cs = idx.map(i => s[i]).sort();
        for (let k = 0; k < idx.length; k++) res[idx[k]] = cs[k];
    }
    return res.join('');
};
