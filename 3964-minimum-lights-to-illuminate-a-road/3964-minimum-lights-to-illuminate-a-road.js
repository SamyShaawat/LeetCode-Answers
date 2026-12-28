/**
 * @param {number[]} lights
 * @return {number}
 */
var minLights = function(lights) {
    const n = lights.length;
    const starts = new Int32Array(n + 1), ends = new Int32Array(n + 1);
    let top = 0, reach = 0;
    for (let i = 0; i < n; ++i) {
        const v = lights[i];
        if (v === 0) continue;
        const l = i - v;
        if (l > reach) {
            starts[top] = reach;
            ends[top++] = l;
        } else {
            while (top > 0 && starts[top - 1] >= l) --top;
            if (top > 0) ends[top - 1] = Math.min(ends[top - 1], l);
        }
        reach = Math.max(reach, i + v + 1);
    }
    let ans = reach < n ? Math.floor((n - reach + 2) / 3) : 0;
    for (let g = 0; g < top; ++g) ans += Math.floor((ends[g] - starts[g] + 2) / 3);
    return ans;
};
