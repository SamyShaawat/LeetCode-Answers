/**
 * @param {string} s
 * @param {string} sub
 * @param {character[][]} mappings
 * @return {boolean}
 */
var matchReplacement = function(s, sub, mappings) {
    const n = s.length, m = sub.length;
    if (m > n) return false;
    if (s.includes(sub)) return true;
    const W = (n + 31) >>> 5;
    const pos = new Array(128).fill(null);
    for (let i = 0; i < n; ++i) {
        const c = s.charCodeAt(i);
        if (pos[c] === null) pos[c] = new Int32Array(W);
        pos[c][i >>> 5] |= 1 << (i & 31);
    }
    const can = new Array(128).fill('');
    for (const [a, b] of mappings) can[a.charCodeAt(0)] += b;
    const q = new Array(128).fill(null);
    const r = new Int32Array(W);
    for (let i = 0; i <= n - m; ++i) r[i >>> 5] |= 1 << (i & 31);
    for (let j = 0; j < m; ++j) {
        const c = sub.charCodeAt(j);
        let a = q[c];
        if (a === null) {
            a = q[c] = new Int32Array(W);
            if (pos[c] !== null) a.set(pos[c]);
            for (let t = 0; t < can[c].length; ++t) {
                const p = pos[can[c].charCodeAt(t)];
                if (p !== null) for (let w = 0; w < W; ++w) a[w] |= p[w];
            }
        }
        const k = j >>> 5, b = j & 31;
        let any = 0;
        for (let w = 0; w + k < W; ++w) {
            let v = a[w + k] >>> b;
            if (b !== 0 && w + k + 1 < W) v |= a[w + k + 1] << (32 - b);
            r[w] &= v;
            any |= r[w];
        }
        for (let w = Math.max(0, W - k); w < W; ++w) r[w] = 0;
        if (any === 0) return false;
    }
    return true;
};