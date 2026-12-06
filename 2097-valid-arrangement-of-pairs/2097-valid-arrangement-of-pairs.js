/**
 * @param {number[][]} pairs
 * @return {number[][]}
 */
var validArrangement = function(pairs) {
    const g = new Map(), deg = new Map();
    for (const [a, b] of pairs) {
        const e = g.get(a);
        if (e) e.push(b); else g.set(a, [b]);
        deg.set(a, (deg.get(a) || 0) + 1);
        deg.set(b, (deg.get(b) || 0) - 1);
    }
    let start = pairs[0][0];
    for (const [k, v] of deg) if (v === 1) { start = k; break; }
    const stack = [start], path = [];
    while (stack.length) {
        const e = g.get(stack[stack.length - 1]);
        if (e && e.length) stack.push(e.pop());
        else path.push(stack.pop());
    }
    const n = pairs.length, res = new Array(n);
    for (let i = 0; i < n; i++) res[i] = [path[n - i], path[n - i - 1]];
    return res;
};
